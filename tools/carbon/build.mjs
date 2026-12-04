import { mkdir } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import * as esbuild from 'esbuild';
import * as sass from 'sass';

const here = path.dirname(fileURLToPath(import.meta.url));
const outDir = path.resolve(here, '../../app/static/vendor/carbon');
await mkdir(outDir, { recursive: true });

await esbuild.build({
  entryPoints: [path.join(here, 'carbon-entry.js')],
  outfile: path.join(outDir, 'carbon.js'),
  bundle: true,
  format: 'esm',
  minify: true,
  sourcemap: false,
  target: ['es2020'],
});

const theme = sass.compile(path.join(here, 'theme.scss'), {
  style: 'compressed',
  loadPaths: [path.join(here, 'node_modules')],
});
const { writeFile } = await import('node:fs/promises');
await writeFile(path.join(outDir, 'theme.css'), theme.css, 'utf8');

console.log(`Wrote ${outDir}`);
