import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import ts from 'typescript';

const source = readFileSync(new URL('../src/utils/renderMarkdown.ts', import.meta.url), 'utf8');
const compiled = ts.transpileModule(source, { compilerOptions: { module: ts.ModuleKind.CommonJS } });
const context = { exports: {} };
vm.runInNewContext(compiled.outputText, context);
const { renderMarkdown } = context.exports;

test('untrusted HTML cannot create executable elements', () => {
  for (const input of [
    '<img src=x onerror=alert(1)>',
    '<svg onload=alert(1)>',
    '</p><script>alert(1)</script>',
    '## <iframe srcdoc="<script>alert(1)</script>">',
    '**<img src=x onerror=alert(1)>**',
  ]) {
    const html = renderMarkdown(input);
    assert.doesNotMatch(html, /<\/?(?:img|svg|script|iframe)\b/i);
    assert.match(html, /&lt;/);
  }
});

test('entities stay text and Markdown formatting remains available', () => {
  assert.match(renderMarkdown('&lt;img&gt;'), /&amp;lt;img&amp;gt;/);
  assert.match(renderMarkdown('## Heading\n\n**bold**'), /<h2[^>]*>Heading<\/h2>/);
  assert.match(renderMarkdown('**bold**'), /<strong[^>]*>bold<\/strong>/);
});

test('lesson illustrations allow only local SVG assets and escape alt attributes', () => {
  const html = renderMarkdown('![Axes " du vol](/illustrations/commandes-de-vol.svg)');
  assert.match(html, /<img src="\/illustrations\/commandes-de-vol.svg"/);
  assert.match(html, /alt="Axes &quot; du vol"/);
  for (const input of [
    '![x](javascript:alert(1))',
    '![x](https://example.com/tracker.svg)',
    '![x](/illustrations/../untrusted.svg)',
    '![x](/illustrations/x.svg" onerror="alert(1))',
  ]) assert.doesNotMatch(renderMarkdown(input), /<img\b/);
});

test('an illustration opens full size in a new tab so a dense appendix can be zoomed on a phone', () => {
  const html = renderMarkdown('Voir ![Annexe : carte](/illustrations/units/us/en/quiz-1.svg)');
  const [, href, inner] = html.match(/<a href="([^"]+)" target="_blank" rel="noopener"[^>]*>(.*?)<\/a>/) ?? [];
  assert.equal(href, '/illustrations/units/us/en/quiz-1.svg');
  assert.match(inner, /<img src="\/illustrations\/units\/us\/en\/quiz-1\.svg" alt="Annexe : carte"/);
  assert.match(inner, /aria-hidden="true"/);
  assert.doesNotMatch(html, /absolute/, 'nothing may cover the drawing');
  assert.doesNotMatch(renderMarkdown('![x](/illustrations/../untrusted.svg)'), /<a\b/);
});

test('source links allow HTTPS without enabling executable URLs or attributes', () => {
  assert.match(renderMarkdown('[Reference](https://example.com/manual?q=1&v=2)'), /href="https:\/\/example.com\/manual\?q=1&amp;v=2"/);
  for (const input of [
    '[unsafe](javascript:alert(1))',
    '[unsafe](data:text/html,test)',
    '[unsafe](https://example.com/" onclick="alert(1))',
  ]) assert.doesNotMatch(renderMarkdown(input), /<a\b/);
});

test('data tables render as scrollable tables with column headers', () => {
  const html = renderMarkdown('Données du manuel :\n\n| Masse | Distance |\n|---|---:|\n| 900 kg | 480 m |\n| 1 000 kg | **560 m** |\n\nAprès.');
  assert.match(html, /<div class="overflow-x-auto[^"]*"><table/);
  assert.deepEqual([...html.matchAll(/<th scope="col"[^>]*>([^<]*)<\/th>/g)].map((m) => m[1]), ['Masse', 'Distance']);
  assert.equal((html.match(/<tr>/g) ?? []).length, 3);
  assert.match(html, /<td[^>]*>1 000 kg<\/td><td[^>]*><strong[^>]*>560 m<\/strong><\/td>/);
  assert.doesNotMatch(html, /\|/);
  assert.doesNotMatch(html, /<p[^>]*>\s*<div class="overflow-x-auto/);
  assert.match(html, /Après\./);
});

test('a table at the end of a question keeps its last row', () => {
  const html = renderMarkdown('Quelle distance ?\n\n| Masse | Distance |\n|---|---|\n| 900 kg | 480 m |');
  assert.match(html, /<td[^>]*>480 m<\/td><\/tr><\/tbody>/);
});

test('table cells stay escaped and keep reviewed links', () => {
  const html = renderMarkdown('| A | B |\n|---|---|\n| <img src=x onerror=alert(1)> | [Ref](https://example.com/a) |');
  assert.doesNotMatch(html, /<img\b/);
  assert.match(html, /<td[^>]*>&lt;img/);
  assert.match(html, /<td[^>]*><a href="https:\/\/example\.com\/a"/);
});

test('pipes without a separator row remain ordinary text', () => {
  const html = renderMarkdown('| pas un tableau |\n| non plus |');
  assert.doesNotMatch(html, /<table/);
  assert.match(html, /\| pas un tableau \|/);
});
