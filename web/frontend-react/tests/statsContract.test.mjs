import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const read = (path) => readFileSync(new URL(path, import.meta.url), 'utf8');

function goJsonFields(source, struct) {
  const body = source.match(new RegExp(`type ${struct} struct \\{([\\s\\S]*?)\\n\\}`))?.[1];
  assert.ok(body, `Go struct ${struct} not found`);
  return [...body.matchAll(/json:"([a-z_]+)/g)].map((m) => m[1]).sort();
}

function tsFields(source, iface) {
  const body = source.match(new RegExp(`export interface ${iface} \\{([\\s\\S]*?)\\n\\}`))?.[1];
  assert.ok(body, `TS interface ${iface} not found`);
  return [...body.matchAll(/^\s*([a-z_]+)\??:/gm)].map((m) => m[1]).sort();
}

test('UserStats matches the JSON of GET /api/stats (domain.StudentStats)', () => {
  assert.deepEqual(tsFields(read('../src/types/index.ts'), 'UserStats'),
    goJsonFields(read('../../../internal/domain/history.go'), 'StudentStats'));
});

test('AdminStats matches the keys sent by GET /api/admin/stats', () => {
  const handler = read('../../../internal/transport/http/learning.go')
    .match(/func AdminStatsHandler[\s\S]*?c\.JSON\(http\.StatusOK, gin\.H\{([\s\S]*?)\}\)/)?.[1];
  assert.ok(handler, 'AdminStatsHandler response not found');
  const keys = [...handler.matchAll(/"([a-z_]+)":/g)].map((m) => m[1]).sort();
  assert.deepEqual(tsFields(read('../src/types/index.ts'), 'AdminStats'), keys);
});
