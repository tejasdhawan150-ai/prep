// Estimates an NCLC level (1-12) and CEFR level for a French writing task or speaking transcript
// from the PrepEve French practice test (TEF Canada / TCF Canada style). Estimates only, not official scores.
// Needs ANTHROPIC_API_KEY set in the Vercel project's environment variables.
const mod = require('@anthropic-ai/sdk');
const Anthropic = mod.default || mod;
const allowed = require('./_mockkey');
const client = new Anthropic();

const CRITERIA = {
  writing_task1: ['Task completion', 'Coherence and organisation', 'Vocabulary', 'Grammar and spelling'],
  writing_task2: ['Task completion', 'Coherence and argument', 'Vocabulary', 'Grammar and spelling'],
  speaking: ['Task completion and interaction', 'Fluency and coherence', 'Vocabulary', 'Grammar']
};

const SCHEMA = {
  type: 'object',
  properties: {
    criteria: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, nclc: { type: 'number' } }, required: ['name', 'nclc'], additionalProperties: false } },
    feedback: { type: 'array', items: { type: 'string' } }
  },
  required: ['criteria', 'feedback'],
  additionalProperties: false
};

const SYSTEM = 'You are an experienced, strict examiner for TEF Canada and TCF Canada. Rate French writing and speaking against the Niveaux de compétence linguistique canadiens (NCLC) descriptors and the CEFR, as a trained examiner would. ' +
  'Give each criterion a whole NCLC level from 1 to 12. Use this alignment: NCLC 1-3 = A1, NCLC 4 = A2, NCLC 5-6 = B1, NCLC 7-8 = B2, NCLC 9-10 = C1, NCLC 11-12 = C2. ' +
  'Do not inflate: an answer that is too short, outside the word range, off topic, not in French, memorised or missing parts of the task must be marked down as the descriptors require. Reaching NCLC 7 needs B2-level control: clear, detailed, well-linked French with a good range and few errors that affect meaning. ' +
  'Then give 3 to 5 short, specific feedback points in simple English. Each names one thing to fix and how, quoting the candidate\'s French and showing a corrected or better French version.';

function lvl(x) { return Math.max(1, Math.min(12, Math.round(Number(x) || 1))); }
function cefr(n) { return n <= 3 ? 'A1' : n === 4 ? 'A2' : n <= 6 ? 'B1' : n <= 8 ? 'B2' : n <= 10 ? 'C1' : 'C2'; }

module.exports = async (req, res) => {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') { res.statusCode = 405; return res.end('{"error":"POST only"}'); }
  const origin = String(req.headers.origin || req.headers.referer || '');
  if (origin && !/^https?:\/\/([a-z0-9-]+\.)*(prepeve\.com|vercel\.app)(\/|:|$)|^https?:\/\/localhost(:|\/|$)/i.test(origin)) { res.statusCode = 403; return res.end('{"error":"forbidden"}'); }

  if (!allowed(req)) { res.statusCode = 403; return res.end('{"error":"forbidden"}'); }

  let body = req.body;
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch (e) { body = null; } }
  const kind = body && body.kind;
  if (!CRITERIA[kind]) { res.statusCode = 400; return res.end('{"error":"bad kind"}'); }
  const text = String(body.text || '').slice(0, 12000).trim();
  const prompt = String(body.prompt || '').slice(0, 5000);
  const words = (text.match(/\S+/g) || []).length;
  const names = CRITERIA[kind];
  const metrics = kind === 'speaking' ? String(body.metrics || '').slice(0, 1500) : '';

  if (words < 10) {
    const crit = {}; names.forEach(n => { crit[n] = 1; });
    return res.end(JSON.stringify({ nclc: 1, cefr: 'A1', criteria: crit, feedback: ['There is almost no answer to mark. Write or speak a full answer in French to get an NCLC estimate.'] }));
  }

  const task = kind === 'speaking'
    ? 'Rate this French speaking practice (two tasks: a role-play where the candidate asks for information, then giving and defending an opinion) from its transcript. The transcript was made by French speech recognition, or typed by the candidate where marked, so ignore punctuation and small transcription errors, and do not mark spelling. In the role-play no examiner answers were recorded, so judge the range, accuracy and register of the questions asked. Do not assess pronunciation. Use the measured timing data, if given, as evidence for fluency.' + (metrics ? '\n\nMeasured from the recording: ' + metrics : '')
    : 'Rate this French ' + (kind === 'writing_task1' ? 'practical message (Task 1)' : 'opinion text (Task 2)') + ' written for a TEF Canada / TCF Canada style practice test. It has ' + words + ' words.';

  try {
    const msg = await client.beta.messages.create({
      model: 'claude-opus-5-5',
      max_tokens: 4000,
      betas: ['server-side-fallback-2026-07-01'],
      fallbacks: 'default',
      output_config: { effort: 'medium', format: { type: 'json_schema', schema: SCHEMA } },
      system: SYSTEM,
      messages: [{ role: 'user', content: task + '\n\nScore these criteria, in this order: ' + names.join('; ') + '.\n\n<task>\n' + prompt + '\n</task>\n\n<candidate_answer>\n' + text + '\n</candidate_answer>' }]
    });
    if (msg.stop_reason === 'refusal') { res.statusCode = 502; return res.end('{"error":"not scored"}'); }
    const block = (msg.content || []).find(b => b.type === 'text');
    const out = JSON.parse(block ? block.text : '{}');
    const crit = {};
    names.forEach((n, i) => { const c = (out.criteria || []).find(x => x.name === n) || (out.criteria || [])[i]; crit[n] = lvl(c ? c.nclc : 1); });
    const vals = names.map(n => crit[n]);
    const nclc = lvl(vals.reduce((a, b) => a + b, 0) / vals.length);
    return res.end(JSON.stringify({ nclc, cefr: cefr(nclc), criteria: crit, feedback: (out.feedback || []).slice(0, 5) }));
  } catch (err) {
    console.error('french-score failed', err && err.status, err && err.message);
    res.statusCode = 502;
    return res.end('{"error":"scoring unavailable"}');
  }
};
