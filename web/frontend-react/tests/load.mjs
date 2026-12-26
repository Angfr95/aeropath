// Loads a source module, and the modules it imports, without a bundler.
import { existsSync, readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';
import ts from 'typescript';

const packages = createRequire(import.meta.url);
const src = fileURLToPath(new URL('../src/', import.meta.url));

/** `replaced` gives the modules to swap, by import name; `globals` the browser objects the code reads. */
export function load(file, { globals = {}, replaced = {} } = {}) {
  const loaded = new Map();
  const open = (absolute) => {
    const found = [absolute, absolute + '.ts', path.join(absolute, 'index.ts')].find((name) => name.endsWith('.ts') && existsSync(name));
    if (!found) throw new Error(`Module not found: ${absolute}`);
    if (loaded.has(found)) return loaded.get(found);
    const exports = {};
    loaded.set(found, exports);
    const code = ts.transpileModule(readFileSync(found, 'utf8'),
      { compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2020 } }).outputText;
    const require = (name) => name in replaced ? replaced[name]
      : name.startsWith('@/') ? open(path.join(src, name.slice(2)))
      : name.startsWith('.') ? open(path.resolve(path.dirname(found), name)) : packages(name);
    vm.runInNewContext(code, { exports, require, Intl, setTimeout, queueMicrotask, ...globals });
    return exports;
  };
  return open(path.join(src, file));
}
