import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import ts from 'typescript';
import { load } from './load.mjs';

const { LANGUAGES, startingPreferences, resolveLanguage } = load('constants/languages.ts');
const start = (lang, units, ...browser) => ({ ...startingPreferences({ lang, units }, browser) });

test('a first visit follows the country of the browser, for the language and for the units', () => {
  assert.deepEqual(start(null, null, 'zh-CN', 'zh'), { lang: 'zh', units: 'aviation_metric' });
  assert.deepEqual(start(null, null, 'en-GB'), { lang: 'en-GB', units: 'imperial' });
  assert.deepEqual(start(null, null, 'en-US', 'en'), { lang: 'en-US', units: 'us' });
  assert.deepEqual(start(null, null, 'es-MX'), { lang: 'es', units: 'metric' });
  assert.deepEqual(start(null, null, 'fr-FR'), { lang: 'fr', units: 'metric' });
});

test('an English speaker outside the UK and the US keeps metric units', () => {
  assert.deepEqual(start(null, null, 'en-AU'), { lang: 'en-GB', units: 'metric' });
});

test('an unsupported language falls back to the next one of the browser, then to English', () => {
  assert.equal(start(null, null, 'pt-BR', 'es-ES').lang, 'es');
  assert.equal(start(null, null, 'pt-BR').lang, 'en-GB');
  assert.equal(start(null, null).lang, 'fr');
});

test('a saved choice always wins, and the former "en" is still understood', () => {
  assert.deepEqual(start('fr', 'us', 'zh-CN'), { lang: 'fr', units: 'us' });
  assert.deepEqual(start('en', null, 'fr-FR'), { lang: 'en-GB', units: 'imperial' });
  assert.deepEqual(start('xx', 'bad', 'de-DE'), { lang: 'de', units: 'metric' });
});

test('every language of the menu has its interface dictionary', () => {
  const { translateLabel } = load('i18n/index.ts');
  for (const { code } of LANGUAGES) {
    const shown = translateLabel(code, 'Leçons');
    assert.ok(shown && (code === 'fr') === (shown === 'Leçons'), code);
  }
  assert.equal(translateLabel('en-US', '{n} leçons', { n: 3 }), '3 lessons');
  assert.equal(translateLabel('fr', '{n} leçons', { n: 3 }), '3 leçons');
  assert.equal(translateLabel('zh', 'texte inconnu'), 'texte inconnu');
  assert.equal(resolveLanguage('zh-Hans-CN').code, 'zh');
});

test('every dictionary translates every text and keeps its blanks', () => {
  const { DICTIONARIES } = load('i18n/index.ts');
  const keys = Object.keys(DICTIONARIES.en);
  const blanks = (text) => [...text.matchAll(/\{\w+\}/g)].map(([b]) => b).sort().join();
  assert.ok(keys.length > 150);
  for (const [lang, dictionary] of Object.entries(DICTIONARIES)) {
    assert.deepEqual(Object.keys(dictionary).filter((key) => !keys.includes(key)), [], lang);
    for (const key of keys) {
      assert.ok(dictionary[key]?.trim(), `${lang}: ${key}`);
      assert.equal(blanks(dictionary[key]), blanks(key), `${lang}: ${key}`);
    }
  }
});

test('no page or component keeps a text of its own: every one goes through the dictionaries', () => {
  const { DICTIONARIES } = load('i18n/index.ts');
  const forgotten = [];
  for (const folder of ['pages', 'components', 'router']) {
    const root = new URL(`../src/${folder}/`, import.meta.url);
    for (const file of readdirSync(root).filter((name) => name.endsWith('.tsx'))) {
      const source = ts.createSourceFile(file, readFileSync(new URL(file, root), 'utf8'), ts.ScriptTarget.ES2020, true, ts.ScriptKind.TSX);
      const visit = (node) => {
        const words = node.getText().replace(/&\w+;/g, '').trim();
        // Text between tags is shown as it is; a quoted text with accents or a sentence must be a key.
        if (ts.isJsxText(node) && /[\p{L}]{2,}/u.test(words) && !['AeroPath', 'min'].includes(words)) forgotten.push(`${file}: ${words}`);
        if (ts.isStringLiteral(node) && /[À-ÿ’]/.test(node.text) && !(node.text in DICTIONARIES.en)) forgotten.push(`${file}: ${node.text}`);
        ts.forEachChild(node, visit);
      };
      visit(source);
    }
  }
  assert.deepEqual(forgotten, []);
});
