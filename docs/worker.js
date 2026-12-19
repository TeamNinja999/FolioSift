// Only the fixed runtime and verified release are downloaded. Never render input as HTML.
const base = 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/';
const wheel = 'https://files.pythonhosted.org/packages/47/5f/f70d6669207fcf55e2932dabb61ba83b84bea97f6ecb07f75f6215353cde/foliosift-0.4.0-py3-none-any.whl';
async function boot() {
  importScripts(base + 'pyodide.js');
  const [py, response] = await Promise.all([loadPyodide({indexURL:base}),fetch(wheel)]);
  if (!response.ok) throw Error('Package unavailable');
  const bytes = await response.arrayBuffer();
  const hash = new Uint8Array(await crypto.subtle.digest('SHA-256',bytes));
  if (Array.from(hash,b=>b.toString(16).padStart(2,'0')).join('') !== '6d22b0bf023d412118023af438aca71bd341bf140a218b61fa80c38b42642c50') throw Error('Package integrity check failed');
  py.unpackArchive(bytes,'zip');
  return py.runPython('from foliosift import extract\nextract');
}
let ready;
self.onmessage = async ({data}) => {
  try {
    ready ||= boot();
    const extract = await ready;
    self.postMessage({text:extract(data)});
  } catch (e) {
    self.postMessage({error:true});
  }
};
