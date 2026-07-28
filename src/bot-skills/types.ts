import type { BotSkillRef } from '../bot-definition/types';

export interface BotSkillLocalMarker {
  schema: 'xiaoba.bot-skill-local.v1';
  localSkillId: string;
  reference?: BotSkillRef;
  origin?: BotSkillRef;
}

export interface BotSkillPackageFile {
  path: string;
  size: number;
  sha256: string;
  contentBase64: string;
}

export interface LocalBotSkillManifestEntry {
  localSkillId: string;
  name: string;
  installName: string;
  path: string;
  contentHash: string;
  files: BotSkillPackageFile[];
  reference?: BotSkillRef;
  origin?: BotSkillRef;
}

export interface BotSkillPackage {
  schema: 'catsco.private-skill-package.v1';
  source?: 'private' | 'public';
  reference: BotSkillRef;
  localSkillId: string;
  name: string;
  contentHash: string;
  createdAt: string;
  origin?: BotSkillRef;
  files: BotSkillPackageFile[];
}

export interface BotSkillSyncBaseEntry {
  localSkillId: string;
  name: string;
  installName: string;
  contentHash: string;
  reference: BotSkillRef;
  origin?: BotSkillRef;
}

export interface BotSkillSyncBase {
  schema: 'xiaoba.bot-skill-sync-base.v1';
  botId: string;
  cloudRevision: number;
  skills: BotSkillSyncBaseEntry[];
  updatedAt: string;
}
