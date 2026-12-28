// Bridge local AIST's web export to the HTML5 uploader using the pinned CLI's codec.
import {constants} from 'node:fs';
import {open, link, unlink, lstat} from 'node:fs/promises';
import {dirname, join, resolve, extname} from 'node:path';
import {pathToFileURL} from 'node:url';
import {randomBytes} from 'node:crypto';

async function build([cli, source, dest, title, ...extra]) {
  if (extra.length || !source || !dest || !title?.trim() || title.length > 100 ||
      /[\u0000-\u001f\u007f]/.test(title) || extname(source).toLowerCase() !== '.zip' ||
      extname(dest).toLowerCase() !== '.zwf') throw Error('input');
  const dir = dirname(cli);
  const {compileZip, inspectZwf} = await import(pathToFileURL(join(dir, 'lib/vendor/zwf/format.mjs')));
  const {sha256, inspectPackageFile} = await import(pathToFileURL(join(dir, 'lib/project-package.mjs')));
  const before = await lstat(source);
  if (!before.isFile() || before.size > 100 * 1024 * 1024) throw Error('source');
  const file = await open(source, constants.O_RDONLY | (constants.O_NOFOLLOW || 0));
  let bytes;
  try {
    const stat = await file.stat();
    if (!stat.isFile() || stat.ino !== before.ino || stat.dev !== before.dev || stat.size !== before.size) throw Error('changed');
    bytes = await file.readFile();
    if (bytes.length !== before.size) throw Error('changed');
  } finally { await file.close(); }
  const zwf = await compileZip(bytes, {title});
  const check = await inspectZwf(zwf.bytes);
  if (!Buffer.from(check.zip).equals(bytes)) throw Error('mismatch');
  const out = resolve(dest);
  const temp = join(dirname(out), '.zwf-' + randomBytes(14).toString('hex') + '.tmp');
  const target = await open(temp, 'wx', 0o600);
  try {
    try { await target.writeFile(zwf.bytes); await target.sync(); } finally { await target.close(); }
    const inspected = await inspectPackageFile(temp);
    if (!inspected.valid || inspected.sha256 !== sha256(zwf.bytes)) throw Error('readback');
    await link(temp, out);
    return {...inspected, source_sha256: sha256(bytes), path: out};
  } finally { await unlink(temp); }
}
try {
  const data = await build(process.argv.slice(2));
  console.log(JSON.stringify({success:true, data}));
} catch (err) {
  const code = err?.code === 'EEXIST' ? 'OUTPUT_EXISTS' : 'JUMP_EXPORT_FAILED';
  console.error(JSON.stringify({success:false, error:{code}}));
  process.exitCode = 1;
}
