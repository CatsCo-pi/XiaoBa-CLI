import { afterEach, describe, test } from 'node:test';
import * as assert from 'node:assert';
import * as fs from 'node:fs';
import * as os from 'node:os';
import * as path from 'node:path';
import { createBotDefinitionSyncService } from '../src/bot-definition/service';
import { canonicalizeBotSkillRefs } from '../src/bot-skills/canonical';

describe('BotDefinition Skill slice', () => {
  const roots: string[] = [];

  afterEach(() => {
    for (const root of roots.splice(0)) fs.rmSync(root, { recursive: true, force: true });
  });

  test('updates Skills without replacing model or prompt fields', () => {
    const runtimeRoot = fs.mkdtempSync(path.join(os.tmpdir(), 'xiaoba-definition-skills-runtime-'));
    const simulatedCloudRoot = fs.mkdtempSync(path.join(os.tmpdir(), 'xiaoba-definition-skills-cloud-'));
    roots.push(runtimeRoot, simulatedCloudRoot);
    const service = createBotDefinitionSyncService({ runtimeRoot, simulatedCloudRoot });
    service.publish('bot-a', { kind: 'catalog', modelId: 'minimax-m3' });
    service.updatePrompt('bot-a', {
      selected: 'custom',
      customSystemPrompt: 'Keep this prompt',
    });

    const result = service.updateSkills('bot-a', [
      { skillId: 'zeta', version: '2.0.0' },
      { skillId: 'alpha', version: '1.0.0' },
    ]);

    assert.deepStrictEqual(result.definition.model, { kind: 'catalog', modelId: 'minimax-m3' });
    assert.equal(result.definition.prompt?.customSystemPrompt, 'Keep this prompt');
    assert.deepStrictEqual(result.definition.skills, [
      { skillId: 'alpha', version: '1.0.0' },
      { skillId: 'zeta', version: '2.0.0' },
    ]);
  });

  test('rejects duplicate Skill IDs and control characters', () => {
    assert.throws(() => canonicalizeBotSkillRefs([
      { skillId: 'same', version: '1' },
      { skillId: 'same', version: '2' },
    ]), /duplicate skillId/);
    assert.throws(() => canonicalizeBotSkillRefs([
      { skillId: 'bad\nid', version: '1' },
    ]), /invalid skillId/);
  });
});
