import { createHash } from 'node:crypto';
import { readFile, mkdir, rm, cp, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
const root = fileURLToPath(new URL('.', import.meta.url));
const dist = join(root, 'dist');
await rm(dist, { recursive: true, force: true });
await mkdir(dist, { recursive: true });
for (const item of ['index.html', 'work-samples.html', 'assets']) await cp(join(root,item), join(dist,item), {recursive:true});
// Refresh the script URL only when its contents change.
const version = createHash('sha256').update(await readFile(join(dist, 'assets/site.js'))).update(await readFile(join(dist, 'assets/site.css'))).digest('hex').slice(0, 12);
for (const page of ['index.html', 'work-samples.html']) {
  const path = join(dist, page);
  const html = await readFile(path, 'utf8');
  await writeFile(path, html.replace('src="assets/site.js"', 'src="assets/site.js?v=' + version + '"').replace('href="assets/site.css"', 'href="assets/site.css?v=' + version + '"'));
}
await writeFile(join(dist,'.nojekyll'),'');
console.log('Built static site in dist/');
