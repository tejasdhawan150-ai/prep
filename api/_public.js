// Shared rules for the AI marking of the mock tests. Not a public endpoint (leading underscore).
// - Private tests: need the access code (header x-pe-key).
// - Public tests (listed in TESTS): no code, but the task text always comes from our own test files, never from the
//   browser, and the number of requests is limited. The counts live in memory on each server instance, so they slow
//   abuse down but are not an exact total. The hard limit on spending is the monthly limit in the Claude Console.
const allowed = require('./_mockkey');
const HOUR = 3600e3, DAY = 24 * HOUR;
const PER_IP_HOUR = 60, PER_IP_DAY = 240, ALL_DAY = /^\d+$/.test(process.env.MOCK_DAILY_LIMIT || '') ? Number(process.env.MOCK_DAILY_LIMIT) : 900;
const seen = new Map();
let day = 0, total = 0;

// The test files are written for the browser (they set window.PE_TEST or window.PE_PTE).
function load(run) {
  const had = 'window' in globalThis, old = globalThis.window;
  globalThis.window = {};
  try { run(); return globalThis.window.PE_PTE || globalThis.window.PE_TEST; }
  catch (e) { console.error('mock test file not loaded', e && e.message); return null; }
  finally { if (had) globalThis.window = old; else delete globalThis.window; }
}
// One line per public test: the file names must stay plain strings so that Vercel includes them in the function.
const TESTS = {
  ielts: { 1: load(() => require('../assets/mock/test1.js')) },
  pte: { 1: load(() => require('../assets/mock-pte/test1.js')), 2: load(() => require('../assets/mock-pte/test2.js')), 3: load(() => require('../assets/mock-pte/test3.js')) },
  celpip: { 'celpip-1': load(() => require('../assets/mock-celpip/test1.js')), 'celpip-2': load(() => require('../assets/mock-celpip/test2.js')), 'celpip-3': load(() => require('../assets/mock-celpip/test3.js')) },
  french: { fr1: load(() => require('../assets/mock-fr/test1.js')), fr2: load(() => require('../assets/mock-fr/test2.js')), fr3: load(() => require('../assets/mock-fr/test3.js')) }
};

function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
function plain(h) { return String(h || '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&ndash;/g, '\u2013').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim(); }
function chart(c) { return c ? '\n\nData shown to the candidate: ' + JSON.stringify(c) : ''; }

const PROMPT = {
  ielts(t, b) {
    if (b.kind === 'speaking') return 'IELTS Speaking test, parts 1 to 3';
    const w = b.module === 'G' ? t.writing.gt : t.writing.academic, k = b.kind === 'writing_task1' ? w.t1 : w.t2;
    return plain(k.prompt) + chart(k.chart);
  },
  pte(t, b) {
    let it = null;
    t.sections.forEach(s => s.items.forEach(x => { if (x.id === b.item && x.type === b.kind) it = x; }));
    if (!it) return '';
    if (it.chart) return 'Image: a line graph.' + chart(it.chart);
    return it.audio ? it.audio.map(x => x[1]).join(' ') : plain(it.text);
  },
  celpip(t, b) {
    if (b.kind === 'speaking') return 'CELPIP-General Speaking Tasks 1 to 4.' + (t.sceneText ? '\n\nWhat the picture for Tasks 3 and 4 shows (use this to judge whether the description and predictions fit the picture): ' + t.sceneText : '');
    return plain(t.writing[b.kind === 'writing_email' ? 0 : 1].prompt);
  },
  french(t, b) {
    if (b.kind === 'speaking') return 'Task 1: ' + plain(t.eo.t1.card) + ' ' + plain(t.eo.t1.task) + '\nTask 2: ' + plain(t.eo.t2.topic) + ' ' + plain(t.eo.t2.task) + ' ' + plain(t.eo.t2.push);
    const w = b.kind === 'writing_task1' ? t.ee.t1 : t.ee.t2;
    return plain(w.prompt) + ' (' + w.min + ' to ' + w.max + ' words)';
  }
};
// Timing text may enter the marking instructions, so only the exact sentences our own pages write are accepted.
const METRICS = {
  ielts: /^Total speaking time \d+s; speech rate (about \d+ words per minute|could not be measured reliably); pauses longer than 1\.5s: \d+ \([\d.]+ per minute of speech\); longest pause [\d.]+s; Part 2 long turn: \d+s of speech \(target 60-120s\)\.$/,
  pte: /^Speaking time [\d.]+s of a \d+s limit; pauses over 1\.5s: \d+; longest pause [\d.]+s\.$/,
  celpip: /^$/,
  french: /^Total speaking time \d+s; speech rate (about \d+ words per minute|not measurable); pauses longer than 1\.5s: \d+; longest pause [\d.]+s\.$/
};

function site(req) {
  const o = String(req.headers.origin || req.headers.referer || '');
  return /^https:\/\/(www\.)?prepeve\.com(\/|$)/i.test(o) || /^https:\/\/prep[a-z0-9-]*\.vercel\.app(\/|$)/i.test(o);
}

// Reads a marking request. Returns { status } when it must be refused, else { full, kind, module, prompt, text, metrics }.
exports.read = (req, exam, kinds, max) => {
  let b = null;
  try { b = req.body; if (typeof b === 'string') b = JSON.parse(b); } catch (e) { b = null; }
  if (!b || typeof b !== 'object' || ['kind', 'text', 'prompt', 'metrics', 'module', 'item'].some(k => b[k] != null && typeof b[k] !== 'string')) return { status: 400 };
  if (!has(kinds, String(b.kind))) return { status: 400 };
  const full = allowed(req);
  let own = '';
  if (!full) {
    const set = TESTS[exam], t = (typeof b.test === 'string' || typeof b.test === 'number') && has(set, String(b.test)) ? set[String(b.test)] : null;
    own = t ? PROMPT[exam](t, b) : '';
    if (!own || !site(req)) return { status: 403 };
  }
  return {
    status: 200, full, kind: b.kind, module: b.module === 'G' ? 'G' : 'A',
    prompt: full ? String(b.prompt || '').slice(0, 6000) : own,
    text: String(b.text || '').slice(0, full || b.kind === 'speaking' ? 12000 : max || 7000).replace(/<\s*\/?\s*(candidate_\w+|task)\b[^>]*>?/gi, ' ').trim(),
    metrics: METRICS[exam].test(b.metrics || '') ? b.metrics || '' : ''
  };
};

// Counts one public marking request. Returns false when the visitor or the whole site is over the limit.
exports.take = req => {
  const now = Date.now(), d = Math.floor(now / DAY);
  if (d !== day) { day = d; total = 0; seen.clear(); }
  if (total >= ALL_DAY) return false;
  const ip = String(req.headers['x-real-ip'] || req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'none';
  const hits = (seen.get(ip) || []).filter(t => now - t < DAY);
  if (hits.length >= PER_IP_DAY || hits.filter(t => now - t < HOUR).length >= PER_IP_HOUR) return false;
  hits.push(now); seen.set(ip, hits); total++;
  if (seen.size > 5000) seen.delete(seen.keys().next().value);
  return true;
};

// The marker's reply as an object, or null when it is cut off, refused or incomplete.
exports.reply = (msg, n) => {
  const block = (msg.content || []).find(b => b.type === 'text');
  if (msg.stop_reason !== 'end_turn' || !block) return null;
  const out = JSON.parse(block.text);
  if (!Array.isArray(out.criteria) || out.criteria.length < n) return null;
  out.feedback = (Array.isArray(out.feedback) ? out.feedback : []).filter(f => String(f).trim()).slice(0, 5).map(f => String(f).slice(0, 600));
  return out;
};

// Marks an answer. When the scores come back without any feedback, asks once more; the first scores are kept if that fails.
exports.mark = async (client, params, n) => {
  const start = Date.now(), first = exports.reply(await client.beta.messages.create(params), n);
  if (!first || first.feedback.length || Date.now() - start > 25000) return first;
  try {
    const again = exports.reply(await client.beta.messages.create(params, { timeout: 25000, maxRetries: 0 }), n);
    return again && again.feedback.length ? again : first;
  } catch (e) { return first; }
};

exports.deny = (res, status) => {
  res.statusCode = status;
  if (status === 429) res.setHeader('Retry-After', '3600');
  return res.end(JSON.stringify({ error: { 400: 'bad request', 403: 'forbidden', 429: 'limit', 502: 'not scored' }[status] }));
};

// A short reason code only (no details), so the cause can be seen without the server logs.
exports.fail = (res, name, err) => {
  console.error(name + ' failed', err && err.status, err && err.message);
  const m = String((err && err.message) || ''), why = /credit balance|billing/i.test(m) ? 'credit' : /spend|usage limit/i.test(m) ? 'spend-limit' : /auth|api key|apiKey/i.test(m) ? 'key' : err && err.status ? 'http' : 'setup';
  res.statusCode = 502;
  return res.end(JSON.stringify({ error: 'scoring unavailable', why, code: (err && err.status) || 0 }));
};
