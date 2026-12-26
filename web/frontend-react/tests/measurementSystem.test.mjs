import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { load } from './load.mjs';

const { measurementText, equivalents } = load('utils/measurementSystem.ts');

test('US and imperial gallons differ; source equations and aviation units remain explicit', () => {
  assert.equal(measurementText('24 L/h', 'us', 'en'), '24 L/h (≈ 6.34 US gal/h)');
  assert.equal(measurementText('24 L/h', 'imperial', 'en'), '24 L/h (≈ 5.28 imp gal/h)');
  assert.equal(measurementText('20 kg', 'us', 'en'), '20 kg (≈ 44.1 lb)');
  assert.equal(measurementText('1,5 m', 'imperial', 'fr'), '1,5 m (≈ 4,92 ft)');
  assert.equal(measurementText('1.5 m', 'us', 'en'), '1.5 m (≈ 4.92 ft)');
  assert.equal(measurementText('30 kg·m', 'us', 'en'), '30 kg·m (≈ 217 lb·ft)');
  assert.equal(measurementText('1,000 kg', 'us', 'en'), '1,000 kg (≈ 2,205 lb)');
  assert.equal(measurementText('1.000 kg', 'us', 'es'), '1.000 kg (≈ 2205 lb)');
  assert.equal(measurementText('1,000.5 kg', 'us', 'en'), '1,000.5 kg (≈ 2,206 lb)');
  assert.equal(measurementText('1,143 m', 'us', 'en', 'fr'), '1,143 m (≈ 3.75 ft)');
  const aviation = '90 kt · 45 NM · 2,000 ft · 15 °C';
  assert.equal(measurementText(aviation, 'us', 'en'), aviation);
  assert.equal(measurementText(aviation, 'metric', 'en'), aviation);
  assert.equal(measurementText('24 × 0.5 = 12 L', 'us', 'en'), '24 × 0.5 = 12 L (≈ 3.17 US gal)');
  assert.equal(measurementText('24 L/h', 'metric', 'fr'), '24 L/h');
});

test('distances and pressures follow the country: statute miles, and inches of mercury in the US only', () => {
  assert.equal(measurementText('8 km', 'us', 'en-US'), '8 km (≈ 4.97 mi)');
  assert.equal(measurementText('8 km', 'imperial', 'en-GB'), '8 km (≈ 4.97 mi)');
  assert.equal(measurementText('1013 hPa', 'us', 'en-US'), '1013 hPa (≈ 29.91 inHg)');
  assert.equal(measurementText('1013 hPa', 'imperial', 'en-GB'), '1013 hPa');
  assert.equal(measurementText('5 m/s and 3 km²', 'us', 'en-US'), '5 m/s and 3 km²');
});

test('Chinese aviation reads heights in metres, distances in kilometres and speeds in km/h', () => {
  const show = (text) => measurementText(text, 'aviation_metric', 'zh');
  assert.equal(show('1 500 ft'), '1 500 ft (≈ 457 m)');
  assert.equal(show('10 NM'), '10 NM (≈ 18.5 km)');
  assert.equal(show('100 kt'), '100 kt (≈ 185 km/h)');
  assert.equal(show('−500 ft/min'), '−500 ft/min (≈ -2.54 m/s)');
  assert.equal(show('高度1500 ft的飞机'), '高度1500 ft (≈ 457 m)的飞机');
  assert.equal(show('15000 ft'), '15000 ft (≈ 4572 m)');
  assert.equal(measurementText('10 000 m', 'us', 'es'), '10 000 m (≈ 32\u202f808 ft)');
  assert.equal(show('60 L, FL 100, 5 m'), '60 L, FL 100, 5 m');
});

test('an equivalent already written beside the value is not repeated', () => {
  assert.equal(measurementText('1 500 ft (457 m)', 'aviation_metric', 'fr'), '1 500 ft (457 m)');
  assert.equal(measurementText('1 500 ft (457 m)', 'us', 'fr'), '1 500 ft (457 m)');
  assert.equal(measurementText('1013,25 hPa = 29,92 inHg', 'us', 'fr'), '1013,25 hPa = 29,92 inHg');
});

test('a conversion exercise never receives its answer', () => {
  const exercise = 'Convertir 10 NM. 18,5 km / 16,1 km';
  assert.equal(measurementText('Convertir 10 NM.', 'aviation_metric', 'fr', 'fr', exercise), 'Convertir 10 NM.');
  assert.equal(measurementText('Convertir 10 NM.', 'aviation_metric', 'fr', 'fr', 'autre'), 'Convertir 10 NM (≈ 18,5 km).');
});

test('the caption of a picture lists the same equivalents as the text', () => {
  assert.deepEqual([...equivalents('24 L/h puis 8 km', 'us', 'fr')], ['24 L/h ≈ 6,34 US gal/h', '8 km ≈ 4,97 mi']);
  assert.deepEqual([...equivalents('24 L/h', 'metric', 'fr')], []);
});

test('link targets and code are preserved; only local illustration variants are selected', () => {
  const input = '[24 L](https://example.com/24L) `24 L`';
  assert.equal(measurementText(input, 'us', 'en'), '[24 L (≈ 6.34 US gal)](https://example.com/24L) `24 L`');
  const image = '![Fuel](/illustrations/en/ppl-fp-001.svg)';
  assert.equal(measurementText(image, 'imperial', 'en'), '![Fuel](/illustrations/units/imperial/en/ppl-fp-001.svg)');
});

test('language and units persist independently, including reload and invalid stored units', () => {
  const saved = new Map();
  const localStorage = { getItem: (key) => saved.get(key) ?? null, setItem: (key, value) => saved.set(key, value) };
  const navigator = { languages: ['fr-FR'] };
  const state = () => load('store/uiStore.ts', { globals: { localStorage, navigator } }).useUIStore.getState();
  // Until units are chosen, they follow the language.
  state().setLang('zh');
  assert.equal(state().measurementSystem, 'aviation_metric');
  state().setLang('en-US');
  assert.equal(state().measurementSystem, 'us');
  // Once chosen, they no longer move.
  state().setMeasurementSystem('imperial');
  state().setLang('es');
  assert.equal(state().currentLang, 'es');
  assert.equal(state().measurementSystem, 'imperial');
  saved.set('aeropath_units', 'bad');
  assert.equal(state().measurementSystem, 'metric');
});

test('all existing French and English illustrations have both unit variants', () => {
  const root = new URL('../public/illustrations/', import.meta.url);
  for (const lang of ['', 'en/']) {
    for (const name of readdirSync(new URL(lang, root)).filter((name) => name.endsWith('.svg'))) {
      for (const system of ['us', 'imperial', 'aviation_metric']) {
        assert.ok(existsSync(new URL(`units/${system}/${lang}${name}`, root)));
      }
    }
  }
  const us = readFileSync(new URL('units/us/en/ppl-fp-001.svg', root), 'utf8');
  const uk = readFileSync(new URL('units/imperial/en/ppl-fp-001.svg', root), 'utf8');
  assert.match(us, /US gal/); assert.match(uk, /imp gal/);
});
