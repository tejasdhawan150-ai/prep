// Opens the AI marking for the public free IELTS mock test, with limits. Not a public endpoint (leading underscore).
// Public requests can only mark the tasks listed here: the task text comes from the test file, never from the browser.
// The counts live in memory on each server instance, so they slow down abuse but are not an exact total.
// The hard limit on spending is the monthly limit set in the Claude Console.
const HOUR = 3600e3, DAY = 24 * HOUR;
const PER_IP_HOUR = 60, PER_IP_DAY = 240, ALL_DAY = /^\d+$/.test(process.env.MOCK_DAILY_LIMIT || '') ? Number(process.env.MOCK_DAILY_LIMIT) : 900;
const seen = new Map();
let day = 0, total = 0;

function load(id) {
  const had = 'window' in globalThis, old = globalThis.window;
  globalThis.window = {};
  try { if (id === 1) require('../assets/mock/test1.js'); return globalThis.window.PE_TEST; }
  finally { if (had) globalThis.window = old; else delete globalThis.window; }
}
const TESTS = { 1: load(1) };

function plain(h) { return String(h || '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim(); }
function chart(c) { return c ? '\n\nData shown to the candidate: ' + JSON.stringify(c) : ''; }

exports.origin = req => {
  const o = String(req.headers.origin || req.headers.referer || '');
  return /^https:\/\/(www\.)?prepeve\.com(\/|$)/i.test(o) || /^https:\/\/prep[a-z0-9-]*\.vercel\.app(\/|$)/i.test(o);
};

// The task text for a public request, or '' when the request is not for a public test.
exports.prompt = body => {
  const t = body && body.test === 1 ? TESTS[1] : null;
  if (!t) return '';
  if (body.kind === 'speaking') return 'IELTS Speaking test, parts 1 to 3';
  const w = body.module === 'G' ? t.writing.gt : t.writing.academic;
  const k = body.kind === 'writing_task1' ? w.t1 : body.kind === 'writing_task2' ? w.t2 : null;
  return k ? plain(k.prompt) + chart(k.chart) : '';
};

// Counts one marking request. Returns false when the visitor or the whole site is over the limit.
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
