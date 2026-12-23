// Rates a CELPIP-General Writing task or a set of Speaking transcripts against the four public CELPIP rating dimensions.
// Needs ANTHROPIC_API_KEY set in the Vercel project's environment variables.
const mod = require('@anthropic-ai/sdk');
const Anthropic = mod.default || mod;
const client = new Anthropic();
const allowed = require('./_mockkey');

const CRITERIA = {
  writing_email: ['Content/Coherence', 'Vocabulary', 'Readability', 'Task Fulfillment'],
  writing_survey: ['Content/Coherence', 'Vocabulary', 'Readability', 'Task Fulfillment'],
  speaking: ['Content/Coherence', 'Vocabulary', 'Listenability', 'Task Fulfillment']
};

const SCHEMA = {
  type: 'object',
  properties: {
    criteria: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, level: { type: 'integer' } }, required: ['name', 'level'], additionalProperties: false } },
    feedback: { type: 'array', items: { type: 'string' } }
  },
  required: ['criteria', 'feedback'],
  additionalProperties: false
};

const SYSTEM = 'You are an experienced, strict CELPIP-General rater. Rate exactly as a trained CELPIP rater would, using the public CELPIP performance standards for each rating dimension. ' +
  'Give each dimension a whole-number CELPIP level from 1 to 12 (CELPIP levels correspond to CLB levels). Do not inflate: a response that is far below the suggested length, off topic, misses parts of the task, or looks memorised must be rated down as the standards require. ' +
  'Then give 3 to 5 short, specific feedback points in simple English, each naming one thing to fix and how, quoting the candidate where useful.';

function lvl(x) { return Math.max(1, Math.min(12, Math.round(Number(x) || 1))); }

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
  const names = CRITERIA[kind];
  const answerOnly = kind === 'speaking' ? text.replace(/^(Task \d.*|Prompt:.*|\[Measured.*)$/gm, '').replace(/^Transcript[^:]*:/gm, '') : text;
  const words = (answerOnly.match(/\S+/g) || []).length;

  if (words < 10) {
    const crit = {}; names.forEach(n => { crit[n] = 0; });
    return res.end(JSON.stringify({ level: 0, criteria: crit, feedback: ['There is almost no answer to rate, so this is reported as M (minimal). Give a full answer to get a level.'] }));
  }

  const task = kind === 'speaking'
    ? 'Rate this CELPIP-General Speaking performance on Tasks 1 to 4 (Giving Advice, Talking about a Personal Experience, Describing a Scene, Making Predictions) as one overall performance. The transcripts were made by speech recognition, or typed by the candidate where marked, so ignore small transcription errors and do not rate spelling or punctuation. ' +
      'Use the measured timing data, where given, as evidence: how soon the candidate started, how long voice was detected compared with the time allowed, and long pauses. Judge Listenability only from what the transcript and timing show, and say in the feedback that pronunciation and intonation could not be heard.'
    : 'Rate this CELPIP-General Writing ' + (kind === 'writing_email' ? 'Task 1 (Writing an Email, 150 to 200 words suggested)' : 'Task 2 (Responding to Survey Questions, 150 to 200 words suggested)') + ' response. It has ' + words + ' words.';

  try {
    const msg = await client.beta.messages.create({
      model: 'claude-opus-5-5',
      max_tokens: 4000,
      betas: ['server-side-fallback-2026-07-01'],
      fallbacks: 'default',
      output_config: { effort: 'medium', format: { type: 'json_schema', schema: SCHEMA } },
      system: SYSTEM,
      messages: [{ role: 'user', content: task + '\n\nRate these dimensions, in this order: ' + names.join('; ') + '.\n\n<task>\n' + prompt + '\n</task>\n\n<candidate_response>\n' + text + '\n</candidate_response>' }]
    });
    if (msg.stop_reason === 'refusal') { res.statusCode = 502; return res.end('{"error":"not scored"}'); }
    const block = (msg.content || []).find(b => b.type === 'text');
    const out = JSON.parse(block ? block.text : '{}');
    const crit = {};
    names.forEach((n, i) => { const c = (out.criteria || []).find(x => x.name === n) || (out.criteria || [])[i]; crit[n] = lvl(c ? c.level : 1); });
    const vals = names.map(n => crit[n]);
    const level = Math.round(vals.reduce((a, b) => a + b, 0) / vals.length);
    return res.end(JSON.stringify({ level, criteria: crit, feedback: (out.feedback || []).slice(0, 5) }));
  } catch (err) {
    console.error('celpip-score failed', err && err.status, err && err.message);
    res.statusCode = 502;
    return res.end('{"error":"scoring unavailable"}');
  }
};
