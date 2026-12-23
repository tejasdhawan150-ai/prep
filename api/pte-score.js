// Estimates PTE-style trait scores for the PrepEve PTE mock test (writing tasks, and the content of Describe Image / Re-tell Lecture transcripts).
// These are practice estimates, not official Pearson scores. Form (word count, one sentence) is checked in the browser.
// Needs ANTHROPIC_API_KEY set in the Vercel project's environment variables.
const mod = require('@anthropic-ai/sdk');
const Anthropic = mod.default || mod;
const allowed = require('./_mockkey');
const client = new Anthropic();

const CRITERIA = {
  swt: [['Content', 2], ['Grammar', 2], ['Vocabulary', 2]],
  sst: [['Content', 2], ['Grammar', 2], ['Vocabulary', 2], ['Spelling', 2]],
  we: [['Content', 3], ['Development, structure and coherence', 2], ['Grammar', 2], ['General linguistic range', 2], ['Vocabulary range', 2], ['Spelling', 2]],
  di: [['Content', 5]],
  rl: [['Content', 5]]
};

const TASK = {
  swt: 'PTE Academic Summarize Written Text: the candidate must summarise the passage in ONE sentence of 5 to 75 words. Content: 2 = all relevant aspects of the passage, 1 = a fair summary missing one or two key points, 0 = misses the main idea or copies unconnected parts. Grammar: 2 = correct grammatical structure, 1 = errors that do not stop communication, 0 = errors that stop communication. Vocabulary: 2 = appropriate word choice, 1 = some lexical errors, 0 = errors that stop communication.',
  sst: 'PTE Academic Summarize Spoken Text: the candidate heard the lecture once and must write a 50 to 70 word summary. Content: 2 = covers the main points and key supporting points, 1 = a fair summary with one or two omissions, 0 = misses the main idea. Grammar 0-2, Vocabulary 0-2 as for written summaries. Spelling: 2 = no errors, 1 = one error, 0 = two or more errors.',
  we: 'PTE Academic Write Essay (200 to 300 words). Content 0-3: 3 = fully addresses the prompt with a clear position and well-developed, relevant support; 0 = off topic or not on the prompt. Development, structure and coherence 0-2. Grammar 0-2. General linguistic range 0-2. Vocabulary range 0-2. Spelling 0-2: 2 = no errors, 1 = one error, 0 = two or more errors.',
  di: 'PTE Academic Describe Image (40 seconds of speech). Mark CONTENT only, 0-5, from a speech-recognition transcript: 5 = describes all key elements, the main trends and relationships, and a conclusion; 3 = describes some key elements and one trend accurately; 1 = mentions very little relevant detail; 0 = nothing relevant. Check figures against the image data. Ignore small transcription errors and do not mark grammar, fluency or pronunciation.',
  rl: 'PTE Academic Re-tell Lecture (40 seconds of speech after hearing a lecture once). Mark CONTENT only, 0-5, from a speech-recognition transcript: 5 = retells the main idea, the key supporting points and the conclusion accurately; 3 = the main idea with some key points; 1 = very little relevant content; 0 = nothing relevant. Ignore small transcription errors and do not mark grammar, fluency or pronunciation.'
};

const SCHEMA = {
  type: 'object',
  properties: {
    criteria: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, score: { type: 'number' } }, required: ['name', 'score'], additionalProperties: false } },
    feedback: { type: 'array', items: { type: 'string' } }
  },
  required: ['criteria', 'feedback'],
  additionalProperties: false
};

const SYSTEM = 'You are an experienced, strict PTE Academic rater. Mark the response trait by trait using the scale given for each trait, in whole numbers only. ' +
  'Do not inflate scores: memorised templates that do not fit the task, off-topic content and copied sentences must be marked down. ' +
  'Then give 3 to 5 short, specific feedback points in simple English, each naming one thing to fix and how, quoting the candidate where useful. Never say that a trainer will check the answer.';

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
  const text = String(body.text || '').slice(0, 8000).trim();
  const prompt = String(body.prompt || '').slice(0, 6000);
  const metrics = String(body.metrics || '').slice(0, 600);
  const words = (text.match(/\S+/g) || []).length;
  const crit = CRITERIA[kind];

  if (words < 5) {
    const out = {}; crit.forEach(([n]) => { out[n] = 0; });
    return res.end(JSON.stringify({ criteria: out, feedback: ['There is almost no answer to mark. Give a full answer to get a score.'] }));
  }

  const spoken = kind === 'di' || kind === 'rl';
  const content = TASK[kind] + '\n\nThe ' + (spoken ? 'transcript' : 'response') + ' has ' + words + ' words.' + (metrics ? ' Measured from the recording: ' + metrics : '') +
    '\n\nScore these traits, in this order, each on its own scale: ' + crit.map(([n, m]) => n + ' (0-' + m + ')').join('; ') + '.' +
    '\n\n<task>\n' + prompt + '\n</task>\n\n<candidate_' + (spoken ? 'transcript' : 'answer') + '>\n' + text + '\n</candidate_' + (spoken ? 'transcript' : 'answer') + '>';

  try {
    const msg = await client.beta.messages.create({
      model: 'claude-opus-5-5',
      max_tokens: 3000,
      betas: ['server-side-fallback-2026-07-01'],
      fallbacks: 'default',
      output_config: { effort: 'medium', format: { type: 'json_schema', schema: SCHEMA } },
      system: SYSTEM,
      messages: [{ role: 'user', content }]
    });
    if (msg.stop_reason === 'refusal') { res.statusCode = 502; return res.end('{"error":"not scored"}'); }
    const block = (msg.content || []).find(b => b.type === 'text');
    const out = JSON.parse(block ? block.text : '{}');
    const scores = {};
    crit.forEach(([n, max], i) => {
      const c = (out.criteria || []).find(x => x.name === n) || (out.criteria || [])[i];
      scores[n] = Math.max(0, Math.min(max, Math.round(c ? Number(c.score) || 0 : 0)));
    });
    return res.end(JSON.stringify({ criteria: scores, feedback: (out.feedback || []).slice(0, 5).map(String) }));
  } catch (err) {
    console.error('pte-score failed', err && err.status, err && err.message);
    res.statusCode = 502;
    return res.end('{"error":"scoring unavailable"}');
  }
};
