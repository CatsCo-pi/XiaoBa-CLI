import type { CatsCoAuthSnapshot } from '../catscompany/local-config';
import type { BotSkillRef } from '../bot-definition/types';
import { canonicalizeBotSkillRefs } from './canonical';

const BOT_SKILLS_REQUEST_TIMEOUT_MS = 10_000;

export interface CloudBotSkills {
  botId: string;
  skills: BotSkillRef[];
  revision: number;
  etag: string;
  updatedAt?: string;
}

export interface BotSkillsCloudClientOptions {
  botId: string;
  auth: CatsCoAuthSnapshot;
  fetchImpl?: typeof fetch;
}

export class BotSkillsCloudConflictError extends Error {
  constructor(
    message: string,
    public readonly currentRevision?: number,
    public readonly currentETag?: string,
  ) {
    super(message);
    this.name = 'BotSkillsCloudConflictError';
  }
}

export async function pullCloudBotSkills(
  options: BotSkillsCloudClientOptions,
): Promise<CloudBotSkills | undefined> {
  const response = await requestCloudBotSkills(options, 'GET');
  if (!response) return undefined;
  return parseCloudBotSkills(options.botId, response);
}

export async function replaceCloudBotSkills(
  options: BotSkillsCloudClientOptions,
  current: Pick<CloudBotSkills, 'etag'>,
  skills: readonly BotSkillRef[],
): Promise<CloudBotSkills> {
  const response = await requestCloudBotSkills(options, 'PATCH', {
    skills: canonicalizeBotSkillRefs(skills),
  }, current.etag);
  if (!response) {
    throw new Error('CatsCo cloud does not support Bot Skill configuration.');
  }
  return parseCloudBotSkills(options.botId, response);
}

function parseCloudBotSkills(
  expectedBotId: string,
  response: CloudResponse,
): CloudBotSkills {
  const botId = String(response.body?.botId || '').trim();
  const revision = Number(response.body?.revision);
  const etag = String(response.etag || '').trim();
  if (
    botId !== String(expectedBotId).trim()
    || !Number.isInteger(revision)
    || revision < 0
    || !etag
  ) {
    throw new Error('CatsCo cloud returned an invalid Bot Skill configuration.');
  }
  const skills = canonicalizeBotSkillRefs(response.body?.skills);
  const updatedAt = String(response.body?.updatedAt || '').trim();
  return {
    botId,
    skills,
    revision,
    etag,
    ...(updatedAt ? { updatedAt } : {}),
  };
}

interface CloudResponse {
  body: any;
  etag: string;
}

async function requestCloudBotSkills(
  options: BotSkillsCloudClientOptions,
  method: 'GET' | 'PATCH',
  body?: unknown,
  ifMatch?: string,
): Promise<CloudResponse | undefined> {
  const apiKey = String(options.auth.apiKey || '').trim();
  const httpBaseUrl = String(options.auth.httpBaseUrl || '').trim().replace(/\/+$/, '');
  if (!apiKey || !httpBaseUrl) return undefined;

  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), BOT_SKILLS_REQUEST_TIMEOUT_MS);
  try {
    const response = await (options.fetchImpl ?? fetch)(
      `${httpBaseUrl}/api/bot/definition/skills`,
      {
        method,
        headers: {
          'Content-Type': 'application/json',
          Authorization: `ApiKey ${apiKey}`,
          ...(ifMatch ? { 'If-Match': ifMatch } : {}),
        },
        body: body === undefined ? undefined : JSON.stringify(body),
        signal: controller.signal,
      },
    );
    if ([404, 405, 501].includes(response.status)) return undefined;
    const text = await response.text();
    let data: any = {};
    if (text) {
      try {
        data = JSON.parse(text);
      } catch {
        data = { raw: text };
      }
    }
    if (response.status === 412) {
      const currentRevision = Number(data?.currentRevision);
      throw new BotSkillsCloudConflictError(
        String(data?.error || 'Bot Skill configuration changed before it was updated.'),
        Number.isInteger(currentRevision) ? currentRevision : undefined,
        response.headers.get('etag') || undefined,
      );
    }
    if (!response.ok) {
      throw new Error(String(
        data?.error?.message
        || data?.error
        || data?.message
        || `CatsCo Bot Skill request failed: ${response.status}`,
      ));
    }
    return { body: data, etag: response.headers.get('etag') || '' };
  } finally {
    clearTimeout(timeout);
  }
}
