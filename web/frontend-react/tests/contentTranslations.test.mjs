import test from 'node:test';
import assert from 'node:assert/strict';
import { load } from './load.mjs';

const settle = () => new Promise((done) => setTimeout(done, 5));
function setup(respond = () => ({})) {
  const calls = [];
  const apiClient = { post: async (url, body) => { calls.push([url, JSON.stringify(body)]); return { data: { translations: await respond(url, body) } }; } };
  const { useContentTranslations, readable } = load('store/contentTranslations.ts', { replaced: { '@/api/client': { apiClient } } });
  const read = (lang, id, part) => useContentTranslations.getState().read(lang, id, part);
  return { calls, read, readable };
}

test('French and English are already in the page: nothing is requested', async () => {
  const { calls, read } = setup();
  assert.equal(read('fr', 'a', 'title'), undefined);
  assert.equal(read('en-US', 'a', 'title'), undefined);
  await settle();
  assert.equal(calls.length, 0);
});

test('a page asks once for all its texts, then reads them', async () => {
  const { calls, read } = setup(() => ({ a: { title: '云' }, b: { title: '雾' } }));
  assert.equal(read('zh', 'a', 'title'), undefined);
  read('zh', 'b', 'title'); read('zh', 'a', 'title');
  await settle();
  assert.deepEqual(calls, [['/api/translations/zh', '{"ids":["a","b"],"full":false}']]);
  assert.equal(read('zh', 'a', 'title').value, '云');
  await settle();
  assert.equal(calls.length, 1);
});

test('a long text is requested only when it is read, and an untranslated one is known as such', async () => {
  const { calls, read } = setup((_, { full }) => full ? { a: { title: '云', content: '云由……' } } : { a: { title: '云' } });
  read('zh', 'a', 'title'); await settle();
  assert.equal(read('zh', 'a', 'content'), undefined);
  await settle();
  assert.equal(calls[1][1], '{"ids":["a"],"full":true}');
  assert.equal(read('zh', 'a', 'content').value, '云由……');
  read('zh', 'missing', 'title'); await settle();
  assert.equal(read('zh', 'missing', 'title').value, undefined);
  assert.notEqual(read('zh', 'missing', 'title'), undefined);
});

test('switching language keeps each one apart; a failure shows the original and can be retried by reloading', async () => {
  const { read } = setup((url) => { if (url.endsWith('es')) throw new Error('offline'); return { a: { title: '云' } }; });
  read('zh', 'a', 'title'); read('es', 'a', 'title'); await settle();
  assert.equal(read('zh', 'a', 'title').value, '云');
  assert.equal(read('es', 'a', 'title').value, undefined);
});

test('a long list is split into requests the server accepts', async () => {
  const { calls, read } = setup();
  for (let i = 0; i < 501; i++) read('es', `q${i}`, 'question');
  await settle();
  assert.deepEqual(calls.map(([, body]) => JSON.parse(body).ids.length), [500, 1]);
});

test('the reader sees the translation, else English, else French, and is told when it is not theirs', () => {
  const { readable } = setup();
  const shown = (...args) => ({ ...readable(...args) });
  assert.deepEqual(shown('zh', { value: '云' }, 'Nuages', 'Clouds'), { text: '云', lang: 'zh', missing: false });
  assert.deepEqual(shown('zh', { value: undefined }, 'Nuages', 'Clouds'), { text: 'Clouds', lang: 'en', missing: true });
  assert.deepEqual(shown('zh', undefined, 'Nuages', 'Clouds'), { text: 'Clouds', lang: 'en', missing: false }); // still loading
  assert.deepEqual(shown('en-GB', undefined, 'Nuages', 'Clouds'), { text: 'Clouds', lang: 'en', missing: false });
  assert.deepEqual(shown('en-GB', undefined, 'Nuages', ''), { text: 'Nuages', lang: 'fr', missing: false });
  assert.deepEqual(shown('fr', undefined, 'Nuages', 'Clouds'), { text: 'Nuages', lang: 'fr', missing: false });
});

test('answers keep their place: an incomplete list of choices is not used', () => {
  const { readable } = setup();
  const choices = (translated) => [...readable('zh', { value: translated }, ['gauche', 'droite'], ['left', 'right']).text];
  assert.deepEqual(choices(['左', '右']), ['左', '右']);
  assert.deepEqual(choices(['左']), ['left', 'right']);
  assert.deepEqual(choices(['左', ' ']), ['left', 'right']);
  assert.deepEqual([...readable('en-US', undefined, ['gauche', 'droite'], ['left']).text], ['gauche', 'droite']);
});
