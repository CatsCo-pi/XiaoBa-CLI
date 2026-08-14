/**
 * Durable store for engine-facing Evidence Review Jobs.
 * Reuses pure graph-store patterns (#107) with engine job payloads.
 *
 * After the Round 9 consolidation this module is the single durable owner of
 * review retry/defer state.
 */

import * as fs from 'fs';
import * as path from 'path';
import { withProcessExclusiveLock } from './process-exclusive-lock';
import {
  EVIDENCE_REVIEW_JOB_SCHEMA_VERSION,
  type EvidenceReviewJob,
  type EvidenceReviewJobStoreState,
  type ReviewWorkClass,
} from './evidence-review-types';

const WORK_CLASS_ORDER: readonly ReviewWorkClass[] = [
  'operational_recovery',
  'live_learning',
  'historical_learning',
  'semantic_reassessment',
];

function emptyState(): EvidenceReviewJobStoreState {
  return {
    schemaVersion: EVIDENCE_REVIEW_JOB_SCHEMA_VERSION,
    jobs: {},
    fairness: {
      nextWorkClass: 'operational_recovery',
      classCursors: {},
      jobCursors: {},
    },
  };
}

function corruptionMarkerPath(filePath: string): string {
  return `${filePath}.state-corrupt`;
}

function latchCorruption(filePath: string, reason: string): string {
  const markerPath = corruptionMarkerPath(filePath);
  fs.mkdirSync(path.dirname(markerPath), { recursive: true });
  if (!fs.existsSync(markerPath)) {
    fs.writeFileSync(
      markerPath,
      `${new Date().toISOString()} ${reason}\n`,
      { encoding: 'utf-8', mode: 0o600 },
    );
  }
  return markerPath;
}

function quarantine(filePath: string, reason: string): void {
  try {
    if (!fs.existsSync(filePath)) return;
    const stamp = new Date().toISOString().replace(/[:.]/g, '-');
    fs.renameSync(filePath, `${filePath}.corrupt.${reason}.${stamp}`);
  } catch {
    // best effort
  }
}

function isJob(value: unknown): value is EvidenceReviewJob {
  if (!value || typeof value !== 'object') return false;
  const job = value as Partial<EvidenceReviewJob>;
  return (
    job.schemaVersion === EVIDENCE_REVIEW_JOB_SCHEMA_VERSION
    && typeof job.jobId === 'string'
    && typeof job.disposition === 'string'
    && job.manifest !== undefined
    && job.basis !== undefined
    && job.quanta !== undefined
  );
}

const TERMINAL_DISPOSITIONS = new Set<EvidenceReviewJob['disposition']>([
  'completed',
  'deferred',
  'superseded',
  'terminal_failed',
]);

function hasSucceededCommitResult(job: EvidenceReviewJob): boolean {
  return Object.values(job.quanta).some(quantum => (
    quantum.kind === 'commit'
    && quantum.state === 'succeeded'
    && quantum.result !== undefined
  ));
}

/**
 * Terminal review jobs never execute their graph again.  Keep their immutable
 * basis/bundle/audit linkage and the succeeded commit result, but discard
 * working copies that are duplicated both in top-level fields and in completed
 * Quantum results.  Active jobs are deliberately untouched.
 *
 * The full commit result is retained because crash/re-entry reconstruction
 * treats it as the authoritative terminal outcome.  The transition audit and
 * branch transcripts remain durable in their own stores.
 */
export function compactTerminalEvidenceReviewJobs(
  state: EvidenceReviewJobStoreState,
): string[] {
  const compactedJobIds: string[] = [];
  for (const job of Object.values(state.jobs)) {
    if (!TERMINAL_DISPOSITIONS.has(job.disposition)) continue;

    // Completed/deferred/superseded jobs from before the commit-result
    // recovery contract may not have an authoritative terminal result. Keep
    // their working payloads so legacy re-entry and successor construction can
    // still use the old fallback paths. terminal_failed jobs have no runnable
    // recovery path and may be compacted without that result.
    if (job.disposition !== 'terminal_failed' && !hasSucceededCommitResult(job)) {
      continue;
    }

    let changed = false;
    for (const field of [
      'authorDossier',
      'verifierDossier',
      'differenceIndex',
      'obligations',
      'obligationDispositions',
      'draft',
      'verifierResult',
      'previousDraft',
      'round1VerifierIssues',
    ] as const) {
      if (job[field] !== undefined) {
        delete job[field];
        changed = true;
      }
    }

    for (const quantum of Object.values(job.quanta)) {
      // A completed commit's durable result is the recovery source of truth.
      // All other terminal Quantum results are intermediate working data.
      if (quantum.kind === 'commit' && quantum.state === 'succeeded') continue;
      if (quantum.result !== undefined) {
        delete quantum.result;
        changed = true;
      }
    }
    if (changed) compactedJobIds.push(job.jobId);
  }
  return compactedJobIds;
}

export function loadEvidenceReviewJobStore(filePath: string): EvidenceReviewJobStoreState {
  if (fs.existsSync(corruptionMarkerPath(filePath))) {
    return { ...emptyState(), stateCorrupt: true };
  }
  if (!fs.existsSync(filePath)) return emptyState();
  try {
    const parsed = JSON.parse(fs.readFileSync(filePath, 'utf8')) as Partial<EvidenceReviewJobStoreState>;
    if (
      !parsed
      || parsed.schemaVersion !== EVIDENCE_REVIEW_JOB_SCHEMA_VERSION
      || !parsed.jobs
      || typeof parsed.jobs !== 'object'
    ) {
      throw new Error('invalid schema');
    }
    const jobs: Record<string, EvidenceReviewJob> = {};
    for (const [jobId, job] of Object.entries(parsed.jobs)) {
      if (!isJob(job) || job.jobId !== jobId) throw new Error('invalid job');
      jobs[jobId] = job;
    }
    const nextWorkClass = WORK_CLASS_ORDER.includes(parsed.fairness?.nextWorkClass as ReviewWorkClass)
      ? (parsed.fairness!.nextWorkClass as ReviewWorkClass)
      : 'operational_recovery';
    return {
      schemaVersion: EVIDENCE_REVIEW_JOB_SCHEMA_VERSION,
      jobs,
      fairness: {
        nextWorkClass,
        classCursors: { ...(parsed.fairness?.classCursors ?? {}) },
        jobCursors: { ...(parsed.fairness?.jobCursors ?? {}) },
      },
    };
  } catch {
    latchCorruption(filePath, 'invalid Evidence Review Job store');
    quarantine(filePath, 'invalid');
    return { ...emptyState(), stateCorrupt: true };
  }
}

export function saveEvidenceReviewJobStore(
  filePath: string,
  state: EvidenceReviewJobStoreState,
): void {
  if (state.stateCorrupt || fs.existsSync(corruptionMarkerPath(filePath))) {
    throw new Error(
      `Cannot save Evidence Review Job store while corruption is latched: ${filePath}`,
    );
  }
  fs.mkdirSync(path.dirname(filePath), { recursive: true });
  const tmpPath = `${filePath}.${process.pid}.${Date.now()}.tmp`;
  try {
    fs.writeFileSync(
      tmpPath,
      JSON.stringify({
        schemaVersion: EVIDENCE_REVIEW_JOB_SCHEMA_VERSION,
        jobs: state.jobs,
        fairness: state.fairness,
      }),
      { encoding: 'utf-8', mode: 0o600 },
    );
    fs.renameSync(tmpPath, filePath);
  } catch (error) {
    try {
      if (fs.existsSync(tmpPath)) fs.unlinkSync(tmpPath);
    } catch {
      // best effort cleanup
    }
    throw error;
  }
}

const STORE_LOCK_RETRY_ATTEMPTS = 50;
const STORE_LOCK_RETRY_DELAY_MS = 5;

function storeLockPath(filePath: string): string {
  return `${filePath}.lock`;
}

/**
 * Atomically load, mutate and persist the whole-file store. The lock never
 * spans asynchronous Quantum execution; it protects only a short read/modify/
 * rename transaction and safely reclaims claims left by dead processes.
 */
export interface EvidenceReviewStoreReconcileResult {
  repairedJobIds: string[];
  backupPath?: string;
}

export interface EvidenceReviewJobStoreCompactionResult {
  compactedJobIds: string[];
  backupPath?: string;
  bytesBefore: number;
  bytesAfter: number;
}

/**
 * Run the terminal-payload compaction as an explicit, locked migration.
 * The first changed run keeps an immutable source copy beside the store so an
 * operator can inspect the exact pre-compaction contents.
 */
export function compactEvidenceReviewJobStore(
  filePath: string,
): EvidenceReviewJobStoreCompactionResult {
  const backupPath = `${filePath}.before-terminal-payload-compaction-v1`;
  return withProcessExclusiveLock(storeLockPath(filePath), () => {
    const bytesBefore = fs.existsSync(filePath) ? fs.statSync(filePath).size : 0;
    const state = loadEvidenceReviewJobStore(filePath);
    if (state.stateCorrupt) {
      throw new Error(`Cannot compact corrupted Evidence Review Job store: ${filePath}`);
    }
    const compactedJobIds = compactTerminalEvidenceReviewJobs(state);
    if (compactedJobIds.length === 0) {
      return { compactedJobIds, bytesBefore, bytesAfter: bytesBefore };
    }
    let preservedPath: string | undefined;
    if (fs.existsSync(filePath) && !fs.existsSync(backupPath)) {
      fs.copyFileSync(filePath, backupPath, fs.constants.COPYFILE_EXCL);
      fs.chmodSync(backupPath, 0o600);
      preservedPath = backupPath;
    } else if (fs.existsSync(backupPath)) {
      preservedPath = backupPath;
    }
    saveEvidenceReviewJobStore(filePath, state);
    return {
      compactedJobIds,
      ...(preservedPath ? { backupPath: preservedPath } : {}),
      bytesBefore,
      bytesAfter: fs.existsSync(filePath) ? fs.statSync(filePath).size : 0,
    };
  }, {
    retryAttempts: STORE_LOCK_RETRY_ATTEMPTS,
    retryDelayMs: STORE_LOCK_RETRY_DELAY_MS,
  });
}

/**
 * Reconcile semantic invariants under the same whole-store lock used by normal
 * mutations. The original bytes are preserved once before the first repair so
 * operators can audit or restore legacy state. Repeated calls are idempotent.
 */
export function reconcileEvidenceReviewJobStore(
  filePath: string,
  reconcileJob: (job: EvidenceReviewJob) => boolean,
): EvidenceReviewStoreReconcileResult {
  const backupPath = `${filePath}.before-stranded-job-reconcile-v1`;
  try {
    return withProcessExclusiveLock(storeLockPath(filePath), () => {
      const state = loadEvidenceReviewJobStore(filePath);
      const repairedJobIds = Object.values(state.jobs)
        .filter(job => reconcileJob(job))
        .map(job => job.jobId)
        .sort((left, right) => left.localeCompare(right, 'en'));
      if (repairedJobIds.length === 0) return { repairedJobIds };

      let preservedPath: string | undefined;
      if (fs.existsSync(filePath) && !fs.existsSync(backupPath)) {
        fs.copyFileSync(filePath, backupPath, fs.constants.COPYFILE_EXCL);
        fs.chmodSync(backupPath, 0o600);
        preservedPath = backupPath;
      } else if (fs.existsSync(backupPath)) {
        preservedPath = backupPath;
      }
      saveEvidenceReviewJobStore(filePath, state);
      return { repairedJobIds, backupPath: preservedPath };
    }, {
      retryAttempts: STORE_LOCK_RETRY_ATTEMPTS,
      retryDelayMs: STORE_LOCK_RETRY_DELAY_MS,
    });
  } catch (error) {
    if (error instanceof Error && error.message.startsWith('Process-exclusive lock is busy:')) {
      throw new Error(`Evidence Review Job store is busy: ${filePath}`);
    }
    throw error;
  }
}

export function mutateEvidenceReviewJobStore<T>(
  filePath: string,
  mutation: (state: EvidenceReviewJobStoreState) => T,
): T {
  try {
    return withProcessExclusiveLock(storeLockPath(filePath), () => {
      const state = loadEvidenceReviewJobStore(filePath);
      const result = mutation(state);
      saveEvidenceReviewJobStore(filePath, state);
      return result;
    }, {
      retryAttempts: STORE_LOCK_RETRY_ATTEMPTS,
      retryDelayMs: STORE_LOCK_RETRY_DELAY_MS,
    });
  } catch (error) {
    if (error instanceof Error && error.message.startsWith('Process-exclusive lock is busy:')) {
      throw new Error(`Evidence Review Job store is busy: ${filePath}`);
    }
    throw error;
  }
}

export function upsertEvidenceReviewJob(
  state: EvidenceReviewJobStoreState,
  job: EvidenceReviewJob,
): void {
  state.jobs[job.jobId] = job;
}

export function evidenceReviewJobStorePathForReviewQueue(reviewQueuePath: string): string {
  return path.join(path.dirname(reviewQueuePath), 'evidence-review-jobs.json');
}

/** Find a deferred job for the given bundle ID. */
export function findDeferredJobByBundleId(
  state: EvidenceReviewJobStoreState,
  bundleId: string,
): EvidenceReviewJob | undefined {
  return Object.values(state.jobs).find(
    job => job.bundle.bundleId === bundleId && job.disposition === 'deferred',
  );
}

/** Find an active operational-recovery job for the given bundle ID. */
export function findOperationalJobByBundleId(
  state: EvidenceReviewJobStoreState,
  bundleId: string,
): EvidenceReviewJob | undefined {
  return Object.values(state.jobs).find(
    job => job.bundle.bundleId === bundleId
      && job.disposition === 'active'
      && job.workClass === 'operational_recovery',
  );
}

export { WORK_CLASS_ORDER };
