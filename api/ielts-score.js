// Scores an IELTS Writing task or Speaking transcript against the public IELTS band descriptors.
// Needs ANTHROPIC_API_KEY set in the Vercel project's environment variables.
const mod = require('@anthropic-ai/sdk');
const Anthropic = mod.default || mod;
const allowed = require('./_mockkey');
const client = new Anthropic();

const CRITERIA = {
  writing_task1: ['Task Achievement', 'Coherence and Cohesion', 'Lexical Resource', 'Grammatical Range and Accuracy'],
  writing_task2: ['Task Response', 'Coherence and Cohesion', 'Lexical Resource', 'Grammatical Range and Accuracy'],
  speaking: ['Fluency and Coherence', 'Lexical Resource', 'Grammatical Range and Accuracy', 'Pronunciation']
};

const SCHEMA = {
  type: 'object',
  properties: {
    criteria: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, band: { type: 'number' } }, required: ['name', 'band'], additionalProperties: false } },
    feedback: { type: 'array', items: { type: 'string' } }
  },
  required: ['criteria', 'feedback'],
  additionalProperties: false
};

const SYSTEM = 'You are an experienced, strict IELTS examiner. Mark exactly as a certified examiner would, using the public IELTS band descriptors. ' +
  'Give each criterion a whole or half band from 0 to 9. Do not inflate scores: an answer under the word limit, off topic, or memorised must be penalised as the descriptors require. ' +
  'Then give 3 to 5 short, specific feedback points in simple English, each naming one thing to fix and how, quoting the candidate where useful.';

function half(x) { return Math.max(0, Math.min(9, Math.round(x * 2) / 2)); }
function roundOverall(x) { const f = Math.floor(x), d = x - f; return d < 0.25 ? f : d < 0.75 ? f + 0.5 : f + 1; }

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
    const crit = {}; names.forEach(n => { crit[n] = words ? 1 : 0; });
    return res.end(JSON.stringify({ band: words ? 1 : 0, criteria: crit, feedback: ['There is almost no answer to mark. Write or speak a full answer to get a band score.'] }));
  }

  const task = kind === 'speaking'
    ? 'Mark this IELTS Speaking test from its transcript (made by speech recognition, so ignore small transcription errors and do not mark spelling or punctuation). Use the measured timing data from the recording, if given, as evidence for Fluency and Coherence: speech rate, how often and how long the candidate paused, and whether the Part 2 long turn reached at least one minute. Estimate Pronunciation only from what the transcript shows, and say in the feedback that this one criterion is a rough estimate because the audio itself was not heard. Never say that a trainer will check it.' + (metrics ? '\n\nMeasured from the recording: ' + metrics : '')
    : 'Mark this IELTS ' + (body.module === 'G' ? 'General Training' : 'Academic') + ' Writing ' + (kind === 'writing_task1' ? 'Task 1' : 'Task 2') + ' response. It has ' + words + ' words. If the task includes chart, table or process data, check the figures and features the candidate reports against it.';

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
    names.forEach((n, i) => { const c = (out.criteria || []).find(x => x.name === n) || (out.criteria || [])[i]; crit[n] = half(c ? Number(c.band) : 0); });
    const vals = names.map(n => crit[n]), avg = vals.reduce((a, b) => a + b, 0) / vals.length;
    const band = kind === 'speaking' ? roundOverall(avg) : Math.floor(avg * 2) / 2;
    return res.end(JSON.stringify({ band, criteria: crit, feedback: (out.feedback || []).slice(0, 5) }));
  } catch (err) {
    console.error('ielts-score failed', err && err.status, err && err.message);
    res.statusCode = 502;
    return res.end('{"error":"scoring unavailable"}');
  }
};
