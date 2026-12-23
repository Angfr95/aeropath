import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import vm from 'node:vm';
import ts from 'typescript';

const require = createRequire(import.meta.url);
const compile = (path) => ts.transpileModule(readFileSync(new URL(path, import.meta.url), 'utf8'),
  { compilerOptions: { module: ts.ModuleKind.CommonJS } }).outputText;

function authStore(me) {
  const apiClient = { get: async () => me(), post: async () => ({}), patch: async () => ({}) };
  const context = { exports: {}, require: (name) => {
    if (name === 'zustand') return require('zustand');
    if (name === '@/api/client') return { apiClient };
    throw new Error(`Unexpected module: ${name}`);
  } };
  vm.runInNewContext(compile('../src/store/authStore.ts'), context);
  return context.exports.useAuthStore;
}

function routeAccess() {
  const context = { exports: {} };
  vm.runInNewContext(compile('../src/router/routeAccess.ts'), context);
  return context.exports.routeAccess;
}

test('a reload waits for the session check instead of redirecting to /login', () => {
  const store = authStore(async () => ({ data: { user: { id: 's1' } } }));
  // Before App's effect runs loadUser(), the session is unknown, not absent.
  assert.equal(routeAccess()(store.getState()), 'wait');
});

test('a valid cookie session opens protected routes after loadUser', async () => {
  const store = authStore(async () => ({ data: { user: { id: 's1' } } }));
  await store.getState().loadUser();
  assert.equal(store.getState().sessionChecked, true);
  assert.equal(routeAccess()(store.getState()), 'allow');
});

test('an absent session redirects only once checked', async () => {
  const store = authStore(async () => { throw new Error('401'); });
  await store.getState().loadUser();
  assert.equal(store.getState().sessionChecked, true);
  assert.equal(routeAccess()(store.getState()), 'redirect');
});

test('logout keeps the session checked so the login page is shown at once', async () => {
  const store = authStore(async () => ({ data: { user: { id: 's1' } } }));
  await store.getState().loadUser();
  await store.getState().logout();
  assert.equal(routeAccess()(store.getState()), 'redirect');
});

function returnPath() {
  const context = { exports: {} };
  vm.runInNewContext(compile('../src/router/routeAccess.ts'), context);
  return context.exports.returnPath;
}

test('after login the student goes back to the page that required it', () => {
  assert.equal(returnPath()({ from: '/history?correct=false' }), '/history?correct=false');
});

test('return path falls back to the dashboard and never leaves the site', () => {
  const back = returnPath();
  for (const state of [undefined, null, {}, { from: 'https://evil.example' }, { from: '//evil.example' }, { from: '/login' }, { from: 42 }]) {
    assert.equal(back(state), '/dashboard', JSON.stringify(state));
  }
});
