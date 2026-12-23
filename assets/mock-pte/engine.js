/* PrepEve PTE mock test engine (PTE Academic format). All scores are estimates, not official Pearson scores. */
(function () {
'use strict';
(window.PE_GATE || Promise.resolve()).then(boot);

function boot() {
var T = window.PE_PTE; if (!T) return;
var $ = function (s, r) { return (r || document).querySelector(s); };
var PRIVATE = !!window.PE_PRIVATE;
var SHEET = 'https://script.google.com/macros/s/AKfycbxV6D1QlPWjlPg7QNH4RBQb3PoyisOElpEaKW_mbFkVkyeBfIJKPi7eiGfO42jUSTYLzg/exec';
var WA = 'https://wa.me/919877714284?text=', LANDING = '/pte-mock-test', API = '/api/pte-score';
var KEY = 'pe_pte_' + T.id;

/* Lead step for the public launch (same as the IELTS test). Skipped while the tests are private. */
var user = { name: 'Tester', phone: '' };
if (!PRIVATE) {
  user = {}; try { user = JSON.parse(localStorage.getItem('pe_mock_user') || '{}'); } catch (e) {}
  if (!user.name && !/[?&]preview=1/.test(location.search)) { location.href = LANDING + '?need=1'; return; }
  if (!user.name) user = { name: 'Preview', phone: '' };
}

/* ---------- test data ---------- */
var SEC = {}, ORDER = [], ITEMS = [];
T.sections.forEach(function (s) {
  SEC[s.k] = s; ORDER.push(s.k);
  var seen = {};
  s.items.forEach(function (it, i) { it.sec = s.k; it.n = i; seen[it.type] = (seen[it.type] || 0) + 1; it.k = seen[it.type]; ITEMS.push(it); });
});
ITEMS.forEach(function (it) { it.many = ITEMS.filter(function (x) { return x.type === it.type; }).length > 1; });

var TY = {
  ra: { name: 'Read Aloud', sk: { S: 5, R: 2 }, tip: 'Read at a steady, natural pace and never go back to correct a word. Smooth delivery is worth more than perfect accuracy.' },
  rs: { name: 'Repeat Sentence', sk: { S: 4, L: 3 }, tip: 'Listen for meaning in chunks of three or four words and copy the speaker\u2019s rhythm. Start speaking straight after the beep.' },
  di: { name: 'Describe Image', sk: { S: 4 }, tip: 'Use a fixed plan: what the image shows, the two or three biggest features with numbers, then a one-sentence conclusion. Keep talking without long pauses.' },
  rl: { name: 'Re-tell Lecture', sk: { S: 3, L: 1 }, tip: 'Note key words while you listen, then retell the main idea, two or three supporting points and the conclusion.' },
  asq: { name: 'Answer Short Question', sk: { S: 1, L: 1 }, tip: 'Build everyday and academic vocabulary, and answer with one word or a short phrase straight after the beep.' },
  swt: { name: 'Summarize Written Text', sk: { W: 2, R: 1 }, tip: 'Write one complex sentence of 25 to 50 words that joins the main idea and the key points with linkers such as \u201calthough\u201d, \u201cwhile\u201d and \u201cwhich\u201d.' },
  we: { name: 'Write Essay', sk: { W: 4 }, tip: 'Plan for two minutes, write four paragraphs of 230 to 280 words, and keep two minutes to check grammar and spelling.' },
  rwfib: { name: 'Reading & Writing: Fill in the Blanks', sk: { R: 3, W: 2 }, tip: 'Check grammar first (part of speech, verb form, singular or plural), then collocation: which word naturally goes with the words around the gap.' },
  mcs: { name: 'Reading: Multiple Choice, Single Answer', sk: { R: 1 }, tip: 'Read the question before the passage, and reject options that are too extreme or that say the opposite of the text.' },
  mcm: { name: 'Reading: Multiple Choice, Multiple Answers', sk: { R: 1 }, tip: 'Only choose options you are sure of. A wrong choice cancels out a right one, so one confident answer beats three guesses.' },
  ro: { name: 'Re-order Paragraphs', sk: { R: 1.5 }, tip: 'Find the opening sentence (it makes sense on its own), then link the rest using pronouns, time words and repeated ideas.' },
  rfib: { name: 'Reading: Fill in the Blanks', sk: { R: 2 }, tip: 'Read the whole sentence around each gap and decide which part of speech you need before you look at the word list.' },
  sst: { name: 'Summarize Spoken Text', sk: { L: 2, W: 1.5 }, tip: 'Write key words as you listen, then write 50 to 70 words: the topic, two or three key points and the conclusion.' },
  lmcm: { name: 'Listening: Multiple Choice, Multiple Answers', sk: { L: 1 }, tip: 'Listen for exact meaning, not matching words. Choose fewer options when unsure, because wrong choices lose marks.' },
  lfib: { name: 'Listening: Fill in the Blanks', sk: { L: 2, W: 1 }, tip: 'Read the transcript before the audio starts and type each word as soon as you hear it. Check spelling at the end.' },
  hcs: { name: 'Highlight Correct Summary', sk: { L: 1, R: 0.5 }, tip: 'Choose the summary that covers the main idea and the conclusion, and reject options with details the speaker never said.' },
  lmcs: { name: 'Listening: Multiple Choice, Single Answer', sk: { L: 1 }, tip: 'Focus on the speaker\u2019s main point and the reason they give, not on details mentioned in passing.' },
  smw: { name: 'Select Missing Word', sk: { L: 1 }, tip: 'Follow the speaker\u2019s argument from the start: the missing words usually complete the main point.' },
  hiw: { name: 'Highlight Incorrect Words', sk: { L: 2, R: 1.5 }, tip: 'Keep your eyes on the word the speaker is saying, and only tap when you are sure it is different. Wrong taps lose marks.' },
  wfd: { name: 'Write from Dictation', sk: { L: 3, W: 2.5 }, tip: 'Start typing as soon as the audio ends, keep the word order, and check plurals, verb endings and spelling. Every correct word earns a mark.' }
};
function INS(it) {
  switch (it.type) {
    case 'ra': return 'Read the text below aloud, as naturally and clearly as you can. You have ' + it.prep + ' seconds to prepare and ' + it.rec + ' seconds to speak. Recording starts after the beep.';
    case 'rs': return 'You will hear a sentence once. Repeat it exactly as you heard it. Recording starts after the beep, and you have ' + it.rec + ' seconds.';
    case 'di': return 'Study the graph. You have ' + it.prep + ' seconds to prepare, then ' + it.rec + ' seconds to describe in detail what it shows.';
    case 'rl': return 'You will hear a lecture once. When it ends, you have ' + it.prep + ' seconds to prepare and then ' + it.rec + ' seconds to retell it in your own words.';
    case 'asq': return 'You will hear a question once. Answer with one word or a few words. Recording starts after the beep.';
    case 'swt': return 'Read the passage and summarise it in one sentence of 5 to 75 words. You have 10 minutes.';
    case 'we': return 'Write an essay of 200 to 300 words on the topic below. You have 20 minutes to plan, write and check it.';
    case 'rwfib': return 'Some words are missing from the text. Choose the best word for each gap from the drop-down list.';
    case 'mcs': return 'Read the text and answer the question. Only one answer is correct.';
    case 'mcm': return 'Read the text and answer the question. More than one answer is correct. Wrong choices lose marks.';
    case 'ro': return 'The sentences below are in the wrong order. Use the arrows to put them back in the right order.';
    case 'rfib': return 'Some words are missing from the text. Tap a gap, then tap the word that fits it. There are more words than gaps, and each word can be used once.';
    case 'sst': return 'You will hear a short lecture once. Write a summary of 50 to 70 words for a classmate who missed it. You have 10 minutes, starting now.';
    case 'lmcm': return 'Listen to the recording and answer the question. More than one answer is correct. Wrong choices lose marks.';
    case 'lfib': return 'Listen and type the missing word in each gap. You will hear the recording once.';
    case 'hcs': return 'Listen to the recording, then choose the paragraph that best summarises it.';
    case 'lmcs': return 'Listen to the recording and answer the question. Only one answer is correct.';
    case 'smw': return 'The last word or words of the recording are replaced by a beep. Choose the option that best completes it.';
    case 'hiw': return 'Some words in the transcript below are different from what the speaker says. As you listen, tap each word that is different. Wrong taps lose marks.';
    case 'wfd': return 'You will hear a sentence once. Type it exactly as you hear it. Every correct word earns a mark.';
  }
  return '';
}
function label(it) { return TY[it.type].name + (it.many ? ' ' + it.k : ''); }

/* ---------- state ---------- */
function fresh() { return { v: 1, ans: {}, sp: {}, ai: {}, done: {}, pos: {}, left: {}, cur: '', sent: 0, started: 0 }; }
var S = fresh();
try { var sv = JSON.parse(localStorage.getItem(KEY) || 'null'); if (sv && sv.v === 1) S = sv; } catch (e) {}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

var main = $('#pm-main'), nav = $('#pm-nav'), timerEl = $('#pm-timer'), lbl = $('#pm-lbl');
$('#pm-cand').textContent = 'Candidate: ' + user.name;
function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
function strip(h) { return String(h || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(); }
function wc(t) { return (String(t || '').trim().match(/\S+/g) || []).length; }
function norm(v) { return String(v || '').toLowerCase().replace(/[\u2018\u2019]/g, "'").replace(/[^a-z0-9' ]+/g, ' ').replace(/\s+/g, ' ').trim(); }
function toks(v) { var n = norm(v); return n ? n.split(' ') : []; }
function fmt(s) { s = Math.max(0, s | 0); return Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); }

/* each screen renders into its own fresh wrapper; listeners bind to that wrapper only */
var scr = null;
function screen(html) { main.innerHTML = '<div id="pm-scr">' + html + '</div>'; scr = $('#pm-scr'); window.scrollTo(0, 0); return scr; }

/* ---------- header timer ---------- */
var tick = null;
function startTimer(key, secs, onEnd, warn) {
  clearInterval(tick); tick = null;
  if (S.left[key] == null) S.left[key] = secs;
  function draw() { var s = Math.max(0, S.left[key]); timerEl.textContent = fmt(s); timerEl.classList.toggle('low', s <= (warn || 60)); }
  draw();
  if (S.left[key] <= 0) { setTimeout(onEnd, 0); return; }
  tick = setInterval(function () { S.left[key]--; draw(); if (S.left[key] % 5 === 0) save(); if (S.left[key] <= 0) { clearInterval(tick); tick = null; save(); onEnd(); } }, 1000);
}
function stopTimer() { clearInterval(tick); tick = null; timerEl.textContent = ''; timerEl.classList.remove('low'); }

/* ---------- run token: every async loop checks it, so an old loop can never continue into a later screen ---------- */
var run = 0, loops = [], curRec = null, pendingNext = false;
function every(fn, ms) { var id = setInterval(fn, ms); loops.push(id); return id; }
function halt() {
  run++; pendingNext = false;
  loops.forEach(clearInterval); loops = [];
  if (synth) try { synth.cancel(); } catch (e) {}
  try { player.onended = player.onerror = null; player.pause(); } catch (e) {}
  if (curRec) curRec.stop();
}

/* ---------- audio: recorded file if present, otherwise the browser voice ---------- */
var synth = window.speechSynthesis || null, voices = [];
function loadVoices() { try { voices = synth.getVoices() || []; } catch (e) { voices = []; } }
if (synth) { loadVoices(); try { synth.addEventListener('voiceschanged', loadVoices); } catch (e) {} }
function pickVoice(g) {
  var en = voices.filter(function (v) { return /^en[-_](GB|AU|US|CA|IE|NZ)/i.test(v.lang); }); if (!en.length) en = voices.filter(function (v) { return /^en/i.test(v.lang); });
  en.sort(function (a, b) { return (/GB/i.test(b.lang) ? 1 : 0) - (/GB/i.test(a.lang) ? 1 : 0); });
  var fem = /female|libby|sonia|serena|kate|hazel|susan|stephanie|fiona|karen|moira|tessa|zira|samantha|natasha|aria|jenny|emma/i, mal = /male|ryan|daniel|george|arthur|oliver|thomas|rishi|alex|fred|david|mark|william|guy|brian/i;
  var pick = en.filter(function (v) { return g === 'F' ? fem.test(v.name) && !/\bmale/i.test(v.name.replace(/female/i, '')) : mal.test(v.name) && !/female/i.test(v.name); });
  return pick[0] || en[g === 'F' ? 0 : Math.min(1, en.length - 1)] || null;
}
function say(text, g, tok) {
  return new Promise(function (res) {
    if (!synth) return res();
    var parts = String(text).match(/[^.!?]+[.!?]*\s*/g) || [String(text)], i = 0;
    (function next() {
      if (tok !== run || i >= parts.length) return res();
      var t = parts[i++].trim(); if (!t) return next();
      var u = new SpeechSynthesisUtterance(t), vo = pickVoice(g), fired = false, wd;
      function go() { if (fired) return; fired = true; clearTimeout(wd); next(); }
      if (vo) u.voice = vo; u.lang = vo ? vo.lang : 'en-GB'; u.rate = 0.95; u.pitch = g === 'F' ? 1.05 : 0.9;
      u.onend = u.onerror = go;
      wd = setTimeout(go, 4000 + t.split(/\s+/).length * 750); /* safety net if the browser never reports the end */
      synth.speak(u);
    })();
  });
}
var player = new Audio(); player.preload = 'auto';
var actx = null;
function unlockAudio() {
  try { player.src = '/assets/mock/audio/silence.mp3'; var p = player.play(); if (p) p.catch(function () {}); } catch (e) {}
  try { if (!actx) actx = new (window.AudioContext || window.webkitAudioContext)(); if (actx.state === 'suspended') actx.resume(); } catch (e) {}
  if (synth) try { var u = new SpeechSynthesisUtterance(' '); u.volume = 0; synth.speak(u); } catch (e) {}
}
function beep() {
  return new Promise(function (res) {
    try { var o = actx.createOscillator(), g = actx.createGain(); o.frequency.value = 880; g.gain.value = 0.12; o.connect(g); g.connect(actx.destination); o.start(); o.stop(actx.currentTime + 0.25); } catch (e) {}
    setTimeout(res, 380);
  });
}
function hiwTokens(text) {
  var out = [], re = /\{([^|}]+)\|([^}]+)\}(\S*)|(\S+)/g, m, i = 0;
  while ((m = re.exec(text))) { if (m[1]) out.push({ i: i++, show: m[1] + m[3], say: m[2] + m[3], err: true }); else out.push({ i: i++, show: m[4], say: m[4], err: false }); }
  return out;
}
function script(it) { if (it.type === 'hiw') return [[it.voice || 'M', hiwTokens(it.text).map(function (x) { return x.say; }).join(' ')]]; return it.audio || []; }
function spoken(it) { return script(it).map(function (l) { return l[1]; }).join(' '); }
function play(it, tok) {
  var L = script(it);
  function voice() { return L.reduce(function (p, l) { return p.then(function () { return say(l[1], l[0], tok); }); }, Promise.resolve()); }
  var file = it.file || (T.audio ? T.audio + it.id + '.mp3' : '');
  if (!file) return voice();
  return new Promise(function (res) {
    var done = false;
    function end() { if (done) return; done = true; player.onended = player.onerror = null; res(); }
    function fb() { if (done) return; done = true; player.onended = player.onerror = null; if (tok === run) voice().then(res); }
    player.onended = end; player.onerror = fb; player.src = file;
    var p = player.play(); if (p) p.catch(fb);
  });
}
var canHear = !!synth || !!T.audio;

/* ---------- microphone, recording and live transcript ---------- */
var MIC = null, BLOBS = {}, URLS = {};
var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
var LANG = /^en-/i.test(navigator.language || '') ? navigator.language : 'en-IN';
function getMic() {
  if (MIC && MIC.active !== false && MIC.getAudioTracks().some(function (t) { return t.readyState === 'live'; })) return Promise.resolve(MIC);
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) return Promise.reject(new Error('no media'));
  return navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } }).then(function (s) { MIC = s; return s; });
}
function dropMic() { if (MIC) MIC.getTracks().forEach(function (t) { t.stop(); }); MIC = null; }
function meterOn(stream, onLevel) {
  try {
    if (!actx) actx = new (window.AudioContext || window.webkitAudioContext)();
    var src = actx.createMediaStreamSource(stream), an = actx.createAnalyser(); an.fftSize = 1024; src.connect(an);
    var buf = new Float32Array(an.fftSize);
    return { read: function () { an.getFloatTimeDomainData(buf); var s = 0; for (var i = 0; i < buf.length; i++) s += buf[i] * buf[i]; var rms = Math.sqrt(s / buf.length); if (onLevel) onLevel(rms); return rms; }, off: function () { try { src.disconnect(); } catch (e) {} } };
  } catch (e) { return null; }
}
function mimeType() {
  if (!window.MediaRecorder || !MediaRecorder.isTypeSupported) return '';
  return ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4', 'audio/ogg;codecs=opus'].filter(function (m) { return MediaRecorder.isTypeSupported(m); })[0] || '';
}
function record(it, secs) {
  return new Promise(function (res) {
    var stx = $('#stx'), stt = $('#stt'), stb = $('#stb'), lvl = $('#lvl'), str = $('#str');
    var prev = '', finals = '', interim = '', confs = [], sess = 0, seen = {}, lastWord = Date.now(), recErr = '', rec = null;
    var mr = null, chunks = [], mt = mimeType(), meter = null, mv = null, t0 = Date.now(), speakMs = 0, started = false, silent = 0, pauses = 0, longest = 0, floor = null, lastVoice = 0;
    var left = secs, done = false, auto = false, iv;
    function text() { return (prev + ' ' + finals + ' ' + interim).replace(/\s+/g, ' ').trim(); }
    function show() { if (str) str.textContent = text() || (Rec ? 'Your words will appear here as you speak.' : 'This browser cannot show your words, but your voice is being recorded.'); }
    function fin() {
      if (done) return; done = true; curRec = null; clearInterval(iv); clearInterval(mv);
      if (meter) meter.off();
      try { if (rec) rec.stop(); } catch (e) {}
      if (stx) stx.textContent = auto ? 'Recording stopped after 3 seconds of silence' : 'Completed';
      if (stb) stb.style.width = '100%'; if (stt) stt.textContent = ''; if (lvl) lvl.style.width = '0';
      var m = meter ? { speak: Math.round(speakMs / 100) / 10, span: Math.round(((lastVoice || t0) - t0) / 100) / 10, pauses: pauses, longest: Math.round(longest / 100) / 10 } : null;
      function finish(blob) {
        if (blob && blob.size) { BLOBS[it.id] = blob; if (URLS[it.id]) URL.revokeObjectURL(URLS[it.id]); URLS[it.id] = URL.createObjectURL(blob); }
        setTimeout(function () { var c = confs.filter(function (x) { return x > 0; }); show(); res({ text: text(), conf: c.length ? Math.round(c.reduce(function (a, b) { return a + b; }, 0) / c.length * 100) / 100 : 0, m: m, rec: !!Rec && !recErr, err: recErr, auto: auto }); }, 700);
      }
      if (mr && mr.state !== 'inactive') { mr.onstop = function () { finish(new Blob(chunks, { type: mr.mimeType || mt || 'audio/webm' })); }; try { mr.stop(); } catch (e) { finish(null); } }
      else finish(null);
    }
    curRec = { stop: fin };
    if (stx) stx.textContent = 'Recording';
    iv = setInterval(function () { left--; if (stt) stt.textContent = fmt(left); if (stb) stb.style.width = Math.min(100, (secs - left) / secs * 100) + '%'; if (left <= 0) fin(); }, 1000);
    if (stt) stt.textContent = fmt(left);
    if (MIC) {
      try { mr = new MediaRecorder(MIC, mt ? { mimeType: mt } : undefined); mr.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); }; mr.start(1000); } catch (e) { mr = null; }
      meter = meterOn(MIC);
      if (meter) mv = setInterval(function () {
        var rms = meter.read(); if (lvl) lvl.style.width = Math.min(100, rms * 500) + '%';
        if (floor === null || rms < floor) floor = rms; else floor += (rms - floor) * 0.001;
        if (rms > Math.max(0.01, floor * 2.5)) { speakMs += 100; if (started && silent >= 1500) { pauses++; longest = Math.max(longest, silent); } silent = 0; started = true; lastVoice = Date.now(); }
        else if (started) {
          silent += 100;
          /* as in the real test, the microphone closes after 3 seconds of silence (only when the transcript has also stopped) */
          if (silent >= 3000 && Date.now() - lastWord >= 3000) { auto = true; fin(); }
        }
      }, 100);
    }
    if (Rec) {
      try {
        rec = new Rec(); rec.lang = LANG; rec.continuous = true; rec.interimResults = true; rec.maxAlternatives = 1;
        rec.onresult = function (e) {
          var f = '', im = '';
          for (var i = 0; i < e.results.length; i++) {
            var r0 = e.results[i][0];
            if (e.results[i].isFinal) { f += r0.transcript + ' '; if (!seen[sess + ':' + i]) { seen[sess + ':' + i] = 1; confs.push(r0.confidence || 0); } } else im += r0.transcript + ' ';
          }
          finals = f; interim = im; lastWord = Date.now(); show();
        };
        rec.onerror = function (e) { if (e.error !== 'no-speech' && e.error !== 'aborted') recErr = e.error || 'error'; };
        rec.onend = function () { prev = (prev + ' ' + finals).trim(); finals = ''; interim = ''; sess++; if (!done && !recErr) try { rec.start(); } catch (e) {} };
        rec.start();
      } catch (e) { recErr = 'start'; }
    }
    show();
  });
}

/* ---------- Describe Image chart (inline SVG line graph) ---------- */
function chart(c) {
  var W = 560, H = 300, L = 46, Rm = 14, Tp = 14, B = 30, pw = W - L - Rm, ph = H - Tp - B;
  var cols = ['#1A56DB', '#DC2626', '#B45309', '#15803D'], dash = ['', '8 5', '2 5', '12 4 2 4'];
  function X(i) { return L + pw * i / (c.x.length - 1); }
  function Y(v) { return Tp + ph * (1 - v / c.max); }
  var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(c.title) + '">';
  for (var v = 0; v <= c.max; v += c.step) s += '<line x1="' + L + '" x2="' + (W - Rm) + '" y1="' + Y(v) + '" y2="' + Y(v) + '" stroke="#E2E8F0"/><text x="' + (L - 8) + '" y="' + (Y(v) + 4) + '" font-size="12" text-anchor="end" fill="#475569">' + v + '%</text>';
  c.x.forEach(function (x, i) { s += '<text x="' + X(i) + '" y="' + (H - 8) + '" font-size="12" text-anchor="middle" fill="#475569">' + esc(x) + '</text>'; });
  c.series.forEach(function (se, k) {
    s += '<polyline fill="none" stroke="' + cols[k] + '" stroke-width="3" stroke-linejoin="round"' + (dash[k] ? ' stroke-dasharray="' + dash[k] + '"' : '') + ' points="' + se[1].map(function (y, i) { return X(i) + ',' + Y(y); }).join(' ') + '"/>';
    se[1].forEach(function (y, i) { s += '<circle cx="' + X(i) + '" cy="' + Y(y) + '" r="4.5" fill="#fff" stroke="' + cols[k] + '" stroke-width="2.5"/>'; });
  });
  return '<figure class="pt-fig"><figcaption>' + esc(c.title) + '</figcaption>' + s + '</svg><ul class="pt-leg">' + c.series.map(function (se, k) { return '<li><svg width="28" height="10" aria-hidden="true"><line x1="0" x2="28" y1="5" y2="5" stroke="' + cols[k] + '" stroke-width="3"' + (dash[k] ? ' stroke-dasharray="' + dash[k] + '"' : '') + '/></svg>' + esc(se[0]) + '</li>'; }).join('') + '</ul></figure>';
}

/* ---------- shared screen parts ---------- */
function head(it) {
  var sec = SEC[it.sec];
  return '<div class="pt-head"><h2>' + TY[it.type].name + '</h2><span class="pm-note">Question ' + (it.n + 1) + ' of ' + sec.items.length + '</span></div><p class="pt-ins">' + INS(it) + '</p>';
}
function statusBox(rec) {
  return '<div class="pt-st" id="st"><div class="pt-st-r"><b id="stx">Get ready</b><span id="stt"></span></div><i class="pt-bar"><u id="stb"></u></i>' +
    (rec ? '<i class="pt-lvl" aria-hidden="true"><u id="lvl"></u></i><div class="pm-tr" id="str" aria-live="polite">Your words will appear here as you speak.</div>' : '') + '</div>';
}
function setSt(t, frac, time) { var a = $('#stx'), b = $('#stb'), c = $('#stt'); if (a) a.textContent = t; if (b && frac != null) b.style.width = Math.round(frac * 100) + '%'; if (c) c.textContent = time || ''; }
function countdown(secs, txt, tok) {
  return new Promise(function (res) {
    var left = secs; setSt(txt + ' ' + left + ' s', 0);
    if (left <= 0) return res();
    var id = every(function () { if (tok !== run) { clearInterval(id); return; } left--; setSt(txt + ' ' + left + ' s', (secs - left) / secs); if (left <= 0) { clearInterval(id); res(); } }, 1000);
  });
}
async function listen(it, tok, wait) {
  if (!canHear) { setSt('Audio is not supported in this browser. Please use Google Chrome.', 0); return; }
  await countdown(wait, 'Audio begins in', tok); if (tok !== run) return;
  setSt('Playing', 1); var b = $('#st'); if (b) b.classList.add('on');
  await play(it, tok); if (tok !== run) return;
  if (it.type === 'smw') await beep();
  if (b) b.classList.remove('on'); setSt('Completed', 1);
}
function drawNav(it) {
  var sec = SEC[it.sec];
  nav.innerHTML = '<span class="pt-prog">' + esc(sec.part) + ' \u00b7 ' + (it.n + 1) + '/' + sec.items.length + '</span><button type="button" class="pm-btn" id="nx">' + (it.n + 1 < sec.items.length ? 'Next' : 'Finish ' + sec.name) + '</button>';
  nav.classList.remove('pm-hide');
  $('#nx').onclick = function () { if (curRec) { pendingNext = true; curRec.stop(); return; } goNext(); };
}

/* ---------- item screens ---------- */
var R_ = {};
async function speakFlow(it, tok, o) {
  if (o.audio) { await listen(it, tok, 3); if (tok !== run) return; }
  if (o.prep) { await countdown(o.prep, 'Recording begins in', tok); if (tok !== run) return; }
  await beep(); if (tok !== run) return;
  var r = await record(it, it.rec);
  S.sp[it.id] = { text: r.text, conf: r.conf, m: r.m, rec: r.rec, err: r.err }; delete S.ai[it.id]; save();
  if (pendingNext) { pendingNext = false; goNext(); return; }
  if (tok !== run) return;
  setSt(r.auto ? 'Recording stopped after 3 seconds of silence. Click Next.' : 'Completed. Click Next.', 1);
}
R_.ra = function (it, tok) { screen(head(it) + '<div class="pt-text">' + esc(it.text) + '</div>' + statusBox(true)); speakFlow(it, tok, { prep: it.prep }); };
R_.rs = function (it, tok) { screen(head(it) + statusBox(true)); speakFlow(it, tok, { audio: 1 }); };
R_.di = function (it, tok) { screen(head(it) + chart(it.chart) + statusBox(true)); speakFlow(it, tok, { prep: it.prep }); };
R_.rl = function (it, tok) { screen(head(it) + '<div class="pt-lect" aria-hidden="true"><span>\ud83c\udf93</span> Lecture</div>' + statusBox(true)); speakFlow(it, tok, { audio: 1, prep: it.prep }); };
R_.asq = function (it, tok) { screen(head(it) + statusBox(true)); speakFlow(it, tok, { audio: 1 }); };

function textBox(it, lo, hi) {
  var ta = $('#ta', scr), w = $('#wc', scr);
  ta.value = S.ans[it.id] || '';
  function upd() { var n = wc(ta.value); w.textContent = 'Total word count: ' + n + (lo && n && (n < lo || n > hi) ? '  (aim for ' + lo + '\u2013' + hi + ')' : ''); w.classList.toggle('warn', !!(lo && n && (n < lo || n > hi))); }
  ta.oninput = function () { S.ans[it.id] = ta.value; save(); upd(); };
  ta.onpaste = ta.ondrop = function (e) { e.preventDefault(); };
  upd();
}
var TA = '<textarea class="pm-ta pt-ta" id="ta" spellcheck="false" autocomplete="off" autocorrect="off" autocapitalize="off" aria-label="Your answer"></textarea><div class="pm-wc" id="wc"></div>';
R_.swt = function (it) { screen(head(it) + '<div class="pm-wr"><div class="pm-pass">' + it.text + '</div><div>' + TA + '</div></div>'); textBox(it, 5, 75); };
R_.we = function (it) { screen(head(it) + '<div class="pm-pass pt-prompt">' + it.text + '</div>' + TA.replace('pt-ta', 'pt-ta pt-tall')); textBox(it, 200, 300); };
R_.sst = function (it, tok) { screen(head(it) + statusBox(false) + TA); textBox(it, 50, 70); listen(it, tok, 5); };

R_.rwfib = function (it) {
  var a = S.ans[it.id] || [];
  var h = it.html.replace(/\[\[(\d+)\]\]/g, function (m, n) {
    var b = it.blanks[n - 1];
    return '<select class="pm-sel" data-b="' + (n - 1) + '" aria-label="Gap ' + n + '"><option value=""></option>' + b.o.map(function (o) { return '<option' + (a[n - 1] === o ? ' selected' : '') + '>' + esc(o) + '</option>'; }).join('') + '</select>';
  });
  screen(head(it) + '<div class="pt-text">' + h + '</div>').onchange = function (e) { var b = e.target.getAttribute('data-b'); if (b == null) return; a[+b] = e.target.value; S.ans[it.id] = a; save(); };
};
function optsHTML(it, multi) {
  var a = S.ans[it.id] || [];
  return '<p class="pt-q"><b>' + esc(it.q) + '</b></p><div class="pm-choice pt-opts">' + it.o.map(function (o, i) {
    return '<label><input type="' + (multi ? 'checkbox' : 'radio') + '" name="o" value="' + i + '"' + (a.indexOf(i) >= 0 ? ' checked' : '') + '> <span><b>' + 'ABCDE'[i] + '</b>&nbsp; ' + esc(o) + '</span></label>';
  }).join('') + '</div>';
}
function bindOpts(it) { scr.onchange = function () { S.ans[it.id] = [].map.call(scr.querySelectorAll('input[name=o]:checked'), function (x) { return +x.value; }); save(); }; }
R_.mcs = function (it) { screen(head(it) + '<div class="pm-split pt-split"><div><div class="pm-pass">' + it.text + '</div></div><div>' + optsHTML(it, false) + '</div></div>'); bindOpts(it); };
R_.mcm = function (it) { screen(head(it) + '<div class="pm-split pt-split"><div><div class="pm-pass">' + it.text + '</div></div><div>' + optsHTML(it, true) + '</div></div>'); bindOpts(it); };
R_.ro = function (it) {
  var ord = (S.ans[it.id] || it.start).slice(); S.ans[it.id] = ord; save();
  screen(head(it) + '<ol class="pt-ro" id="ro"></ol>');
  function draw(focus) {
    $('#ro', scr).innerHTML = ord.map(function (p, j) {
      return '<li><span class="pt-ro-t">' + esc(it.paras[p]) + '</span><span class="pt-ro-b"><button type="button" data-m="' + j + ':-1" aria-label="Move up"' + (j === 0 ? ' disabled' : '') + '>\u25b2</button><button type="button" data-m="' + j + ':1" aria-label="Move down"' + (j === ord.length - 1 ? ' disabled' : '') + '>\u25bc</button></span></li>';
    }).join('');
    if (focus) { var f = scr.querySelector('[data-m="' + focus + '"]'); if (f && !f.disabled) f.focus(); }
  }
  draw();
  scr.onclick = function (e) {
    var b = e.target.closest('button[data-m]'); if (!b) return;
    var p = b.getAttribute('data-m').split(':'), j = +p[0], d = +p[1], k = j + d; if (k < 0 || k >= ord.length) return;
    var t = ord[j]; ord[j] = ord[k]; ord[k] = t; S.ans[it.id] = ord; save(); draw(k + ':' + d);
  };
};
R_.rfib = function (it) {
  var a = S.ans[it.id] || [], act = 0, n = it.a.length; S.ans[it.id] = a;
  var h = it.html.replace(/\[\[(\d+)\]\]/g, function (m, k) { return '<button type="button" class="pt-gap" data-g="' + (k - 1) + '" aria-label="Gap ' + k + '"></button>'; });
  screen(head(it) + '<div class="pt-text">' + h + '</div><div class="pt-bank" aria-label="Word list">' + it.bank.map(function (w) { return '<button type="button" class="pt-chip" data-w="' + esc(w) + '">' + esc(w) + '</button>'; }).join('') + '</div><p class="pm-note">Tap a gap to choose it, then tap a word. Tap a filled gap twice to empty it.</p>');
  function draw() {
    [].forEach.call(scr.querySelectorAll('.pt-gap'), function (g) { var i = +g.getAttribute('data-g'); g.textContent = a[i] || '\u2003' + (i + 1) + '\u2003'; g.classList.toggle('on', i === act); g.classList.toggle('full', !!a[i]); });
    [].forEach.call(scr.querySelectorAll('.pt-chip'), function (c) { c.classList.toggle('used', a.indexOf(c.getAttribute('data-w')) >= 0); });
  }
  draw();
  scr.onclick = function (e) {
    var g = e.target.closest('.pt-gap'), c = e.target.closest('.pt-chip');
    if (g) { var i = +g.getAttribute('data-g'); if (i === act && a[i]) a[i] = ''; act = i; }
    else if (c) {
      var w = c.getAttribute('data-w'); for (var x = 0; x < n; x++) if (a[x] === w) a[x] = '';
      a[act] = w; for (var y = 1; y <= n; y++) { var z = (act + y) % n; if (!a[z]) { act = z; break; } }
    } else return;
    S.ans[it.id] = a; save(); draw();
  };
};

R_.lmcm = function (it, tok) { screen(head(it) + statusBox(false) + optsHTML(it, true)); bindOpts(it); listen(it, tok, 5); };
R_.lmcs = function (it, tok) { screen(head(it) + statusBox(false) + optsHTML(it, false)); bindOpts(it); listen(it, tok, 5); };
R_.hcs = R_.lmcs; R_.smw = R_.lmcs;
R_.lfib = function (it, tok) {
  var a = S.ans[it.id] || [];
  var h = it.html.replace(/\[\[(\d+)\]\]/g, function (m, k) { return '<input class="pm-in" data-b="' + (k - 1) + '" value="' + esc(a[k - 1] || '') + '" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Gap ' + k + '">'; });
  screen(head(it) + statusBox(false) + '<div class="pt-text">' + h + '</div>').oninput = function (e) { var b = e.target.getAttribute('data-b'); if (b == null) return; a[+b] = e.target.value; S.ans[it.id] = a; save(); };
  listen(it, tok, 5);
};
R_.hiw = function (it, tok) {
  var a = S.ans[it.id] || []; S.ans[it.id] = a;
  screen(head(it) + statusBox(false) + '<div class="pt-text pt-hiw">' + hiwTokens(it.text).map(function (x) { return '<button type="button" class="pt-w' + (a.indexOf(x.i) >= 0 ? ' on' : '') + '" data-i="' + x.i + '" aria-pressed="' + (a.indexOf(x.i) >= 0) + '">' + esc(x.show) + '</button>'; }).join(' ') + '</div>').onclick = function (e) {
    var b = e.target.closest('.pt-w'); if (!b) return; var i = +b.getAttribute('data-i'), k = a.indexOf(i);
    if (k >= 0) a.splice(k, 1); else a.push(i); b.classList.toggle('on', k < 0); b.setAttribute('aria-pressed', String(k < 0)); S.ans[it.id] = a; save();
  };
  listen(it, tok, 7);
};
R_.wfd = function (it, tok) {
  screen(head(it) + statusBox(false) + '<input class="pm-in pt-line" id="wfd" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Type the sentence">');
  var el = $('#wfd', scr); el.value = S.ans[it.id] || ''; el.oninput = function () { S.ans[it.id] = el.value; save(); }; el.onpaste = function (e) { e.preventDefault(); };
  listen(it, tok, 5).then(function () { if (tok === run) try { el.focus(); } catch (e) {} });
};

/* ---------- navigation ---------- */
function showItem(k, i) {
  halt(); var sec = SEC[k], it = sec.items[i];
  if (!it) return finishSec(k);
  var tok = run;
  S.cur = k; S.pos[k] = i; save();
  lbl.textContent = sec.part;
  if (k === 'R') startTimer('R', sec.time, function () { finishSec('R'); });
  else if (k === 'L') { if (it.type === 'sst') startTimer(it.id, it.time, goNext); else startTimer('L', sec.time, function () { finishSec('L'); }); }
  else if (k === 'W') startTimer(it.id, it.time, goNext);
  else stopTimer();
  drawNav(it);
  R_[it.type](it, tok);
}
function goNext() { var k = S.cur; if (!k) return home(); halt(); showItem(k, (S.pos[k] || 0) + 1); }
function finishSec(k) {
  halt(); stopTimer(); nav.classList.add('pm-hide');
  S.done[k] = 1; S.cur = ''; delete S.pos[k]; S.sent = 0; save();
  if (k === 'S') dropMic();
  var nx = ORDER.filter(function (x) { return !S.done[x]; })[0];
  lbl.textContent = T.title;
  screen('<div class="pm-card"><h2>' + SEC[k].name + ' complete</h2><p>Your answers are saved on this device.' + (k === 'S' ? ' Your recordings are kept in this browser tab until you close or reload it.' : '') + '</p><div class="pm-row">' +
    (nx ? '<button class="pm-btn" id="cn">Continue: ' + SEC[nx].name + '</button>' : '') + '<button class="pm-btn ' + (nx ? 'ghost' : '') + '" id="rs">See my scores</button><button class="pm-btn ghost" id="mn">Test menu</button></div></div>');
  if (nx) $('#cn').onclick = function () { intro(nx); };
  $('#rs').onclick = results; $('#mn').onclick = home;
}

/* ---------- home and section intros ---------- */
var SHORT = 'This mock follows the PTE Academic format, with passages and recordings of real exam length, but it is shorter than the real exam. The real test takes about two hours and has more questions of each type. Two newer speaking tasks, Summarize Group Discussion and Respond to a Situation, are not included yet.';
function home() {
  halt(); stopTimer(); nav.classList.add('pm-hide'); lbl.textContent = T.title;
  var next = ORDER.filter(function (k) { return !S.done[k]; })[0], any = ORDER.some(function (k) { return S.done[k]; });
  screen('<div class="pm-card"><h2>' + esc(T.title) + '</h2><p>Practise the full PTE Academic format in one sitting, or one part at a time. You get an estimated score on the 10\u201390 PTE scale, the correct answer and a short explanation for every question, and a breakdown of where you lost marks.</p>' +
    '<p class="pm-warn">' + SHORT + '</p>' +
    '<div class="pm-choice">' + ORDER.map(function (k) {
      var s = SEC[k], d = S.done[k], c = S.cur === k;
      return '<div class="pt-row"><span class="pt-row-i" aria-hidden="true">' + (d ? '\u2705' : c ? '\u25d4' : '\u25cb') + '</span><span class="pt-row-t"><b>' + s.name + '</b> <span class="pm-note">' + s.part + '</span><br><span class="pm-note">' + s.note + (c ? ' \u00b7 stopped at question ' + ((S.pos[k] || 0) + 1) : '') + '</span></span><button type="button" class="pm-btn pm-sm' + (d ? ' ghost' : '') + '" data-sec="' + k + '">' + (d ? 'Redo' : c ? 'Continue' : 'Practise') + '</button></div>';
    }).join('') + '</div>' +
    '<div class="pm-row">' + (next ? '<button class="pm-btn" id="go">' + (any || S.cur ? 'Continue full test: ' : 'Start full test: ') + SEC[next].name + '</button>' : '') +
    (any ? '<button class="pm-btn ' + (next ? 'ghost' : '') + '" id="res">See my scores</button><button class="pm-btn ghost" id="reset">Start again</button>' : '') + '</div>' +
    '<p class="pm-note" style="margin-top:16px">You need speakers or headphones and a microphone. Google Chrome on a laptop or Android phone works best, because it can turn your speech into text for scoring. Your speaking recordings stay on this device: they are not uploaded, and they are lost when you close or reload the page.</p></div>');
  scr.onclick = function (e) {
    var b = e.target.closest('[data-sec]'); if (!b) return; var k = b.getAttribute('data-sec');
    if (S.done[k]) { if (!confirm('Redo ' + SEC[k].name + '? Your earlier answers for it will be cleared.')) return; redo(k); }
    intro(k);
  };
  var go = $('#go'), rs = $('#reset'), re = $('#res');
  if (go) go.onclick = function () { intro(next); };
  if (re) re.onclick = results;
  if (rs) rs.onclick = function () { if (confirm('Delete all your answers and start again?')) { try { localStorage.removeItem(KEY); } catch (e) {} BLOBS = {}; S = fresh(); home(); } };
}
function redo(k) {
  SEC[k].items.forEach(function (it) { delete S.ans[it.id]; delete S.sp[it.id]; delete S.ai[it.id]; delete S.left[it.id]; delete BLOBS[it.id]; });
  delete S.left[k]; delete S.done[k]; delete S.pos[k]; if (S.cur === k) S.cur = ''; S.sent = 0; save();
}
function intro(k) {
  halt(); stopTimer(); nav.classList.add('pm-hide'); var s = SEC[k]; lbl.textContent = s.part;
  if (!S.started) { S.started = 1; save(); track('start'); }
  var resume = S.cur === k && S.pos[k] ? S.pos[k] : 0;
  var txt = {
    S: 'Eight speaking tasks: Read Aloud, Repeat Sentence, Describe Image, Re-tell Lecture and Answer Short Question. Each recording starts after a short beep and cannot be paused or redone. As in the real test, the microphone closes if you stay silent for 3 seconds.',
    W: 'Two writing tasks, each with its own timer: Summarize Written Text (10 minutes) and Write Essay (20 minutes). Spell-check is turned off, as in the real test.',
    R: 'Six reading tasks with one shared 12-minute timer. The real Reading part lasts about 30 minutes and has more questions, so the time here is scaled down to match.',
    L: 'Summarize Spoken Text has its own 10-minute timer. The other eight tasks share a 14-minute timer. Each recording plays once, and you can answer while it plays.'
  }[k];
  if ((k === 'S' || k === 'L') && !canHear) { screen('<div class="pm-card"><h2>Audio is not supported in this browser</h2><p>Please open this test in Google Chrome to take this part.</p><div class="pm-row"><button class="pm-btn ghost" id="mn">Test menu</button></div></div>'); $('#mn').onclick = home; return; }
  screen('<div class="pm-card"><h2>' + s.name + '</h2><p class="pm-note">' + s.part + '</p><p>' + txt + '</p>' +
    (k === 'S' ? '<p><b>Microphone check.</b> Tap the button and allow microphone access. Say a few words: the bar should move.</p><i class="pt-lvl big" aria-hidden="true"><u id="mlvl"></u></i><p class="pm-note" id="mmsg"></p>' + (Rec ? '' : '<p class="pm-warn">This browser cannot turn speech into text, so your speaking answers cannot be scored here. You can still record them and play them back. Use Google Chrome for scoring.</p>') : '') +
    (k === 'L' ? '<p><b>Sound check.</b> Put on headphones if you can, then play the test sentence and set a comfortable volume.</p>' : '') +
    '<div class="pm-row">' + (k === 'S' ? '<button class="pm-btn" id="mchk">Check my microphone</button>' : '') + (k === 'L' ? '<button class="pm-btn ghost" id="snd">Play test sentence</button>' : '') +
    '<button class="pm-btn' + (k === 'S' ? ' pm-hide' : '') + '" id="beg">' + (resume ? 'Continue from question ' + (resume + 1) : 'Start ' + s.name) + '</button><button class="pm-btn ghost" id="mn">Test menu</button></div></div>');
  $('#mn').onclick = home;
  $('#beg').onclick = function () { unlockAudio(); showItem(k, resume); };
  if (k === 'L') $('#snd').onclick = function () { unlockAudio(); halt(); say('This is a sound check. If you can hear this sentence clearly, you are ready to start the listening part.', 'F', run); };
  if (k === 'S') $('#mchk').onclick = function () {
    unlockAudio(); var msg = $('#mmsg');
    getMic().then(function (st) {
      var m = meterOn(st, function (r) { var l = $('#mlvl'); if (l) l.style.width = Math.min(100, r * 500) + '%'; });
      if (m) every(function () { m.read(); }, 100);
      msg.textContent = 'Your microphone is working. When you are ready, start the speaking tasks.'; $('#beg').classList.remove('pm-hide'); $('#mchk').classList.add('pm-hide');
    }).catch(function () { msg.textContent = 'The microphone could not be used. Allow microphone access for this site in your browser settings, then tap the button again.'; });
  };
}

/* ---------- scoring (estimates) ---------- */
function align(t, g) {
  var n = t.length, m = g.length, d = [], i, j;
  for (i = 0; i <= n; i++) { d[i] = []; for (j = 0; j <= m; j++) d[i][j] = 0; }
  for (i = n - 1; i >= 0; i--) for (j = m - 1; j >= 0; j--) d[i][j] = t[i] === g[j] ? d[i + 1][j + 1] + 1 : Math.max(d[i + 1][j], d[i][j + 1]);
  var hit = t.map(function () { return false; }); i = 0; j = 0;
  while (i < n && j < m) { if (t[i] === g[j]) { hit[i] = true; i++; j++; } else if (d[i + 1][j] >= d[i][j + 1]) i++; else j++; }
  return { n: d[0][0], hit: hit };
}
function target(it) { return it.type === 'ra' ? it.text : spoken(it); }
function keyHits(it, text) { var t = String(text || '').toLowerCase(); return it.keys.filter(function (k) { return k.some(function (w) { return t.indexOf(w) >= 0; }); }).length; }
function keyScore(it, text, max) { return Math.round(max * Math.min(1, keyHits(it, text) / (it.keys.length * 0.75))); }
var W_CRIT = {
  swt: [['Content', 2], ['Grammar', 2], ['Vocabulary', 2]],
  sst: [['Content', 2], ['Grammar', 2], ['Vocabulary', 2], ['Spelling', 2]],
  we: [['Content', 3], ['Development, structure and coherence', 2], ['Grammar', 2], ['General linguistic range', 2], ['Vocabulary range', 2], ['Spelling', 2]]
};
var FORM_MAX = { swt: 1, sst: 2, we: 2 };
function formOf(it, txt) {
  var n = wc(txt);
  if (it.type === 'swt') { var sents = String(txt).trim().split(/[.!?]+(?:\s+|$)/).filter(function (x) { return x.trim(); }).length; return n >= 5 && n <= 75 && sents === 1 ? 1 : 0; }
  if (it.type === 'sst') return n >= 50 && n <= 70 ? 2 : n >= 40 && n <= 100 ? 1 : 0;
  return n >= 200 && n <= 300 ? 2 : n >= 120 && n <= 380 ? 1 : 0;
}
function fluency(m, n) {
  if (!m || !m.span || m.span < 1.5) return null;
  var wpm = n / (m.span / 60), s = 5;
  if (wpm < 70) s -= 2; else if (wpm < 100) s -= 1;
  if (wpm > 210) s -= 1;
  s -= Math.min(3, m.pauses);
  return Math.max(0, Math.min(5, s));
}
function sum(tr) { return tr.reduce(function (a, x) { return a + x[1]; }, 0); }
function sumMax(tr) { return tr.reduce(function (a, x) { return a + x[2]; }, 0); }
var AIFAIL = {};
function scoreItem(it) {
  var a = S.ans[it.id], t = it.type, r = { got: 0, max: 1 }, c, w;
  switch (t) {
    case 'rwfib': r.max = it.blanks.length; r.got = it.blanks.filter(function (b, i) { return a && a[i] === b.a; }).length; return r;
    case 'rfib': case 'lfib': r.max = it.a.length; r.got = it.a.filter(function (x, i) { return a && norm(a[i]) === norm(x); }).length; return r;
    case 'mcs': case 'lmcs': case 'hcs': case 'smw': r.got = a && a.length === 1 && a[0] === it.a[0] ? 1 : 0; return r;
    case 'mcm': case 'lmcm': r.max = it.a.length; c = 0; w = 0; (a || []).forEach(function (x) { if (it.a.indexOf(x) >= 0) c++; else w++; }); r.got = Math.max(0, c - w); return r;
    case 'ro': var o = a || it.start; r.max = o.length - 1; for (var j = 0; j < o.length - 1; j++) if (o[j + 1] === o[j] + 1) r.got++; return r;
    case 'hiw': var E = hiwTokens(it.text).filter(function (x) { return x.err; }).map(function (x) { return x.i; }); r.max = E.length; c = 0; w = 0; (a || []).forEach(function (x) { if (E.indexOf(x) >= 0) c++; else w++; }); r.got = Math.max(0, c - w); return r;
    case 'wfd': var tw = toks(spoken(it)), bag = {}; toks(a).forEach(function (x) { bag[x] = (bag[x] || 0) + 1; }); r.max = tw.length; tw.forEach(function (x) { if (bag[x]) { bag[x]--; r.got++; } }); return r;
    case 'swt': case 'sst': case 'we': return scoreWrite(it);
  }
  return scoreSpeak(it);
}
function scoreWrite(it) {
  var txt = S.ans[it.id] || '', t = it.type, full = FORM_MAX[t] + W_CRIT[t].reduce(function (a, x) { return a + x[1]; }, 0);
  if (!txt.trim()) return { got: 0, max: full, note: 'Not answered.' };
  var form = formOf(it, txt), ai = S.ai[it.id], tr = [['Form', form, FORM_MAX[t]]], basic = false;
  if (ai && ai.criteria) W_CRIT[t].forEach(function (x) { tr.push([x[0], Math.max(0, Math.min(x[1], Math.round(+ai.criteria[x[0]] || 0))), x[1]]); });
  else { var cm = W_CRIT[t][0][1]; tr.push(['Content (key points only)', keyScore(it, txt, cm), cm]); basic = true; }
  if (form === 0 || tr[1][1] === 0) tr.forEach(function (x) { x[1] = 0; });
  return { got: sum(tr), max: sumMax(tr), traits: tr, basic: basic, pending: !ai && !AIFAIL[it.id] && form > 0, zero: form === 0 ? 'Form is 0, so in PTE scoring the other traits are not marked.' : tr[1][1] === 0 ? 'Content is 0, so the other traits are not marked.' : '' };
}
function scoreSpeak(it) {
  var sp = S.sp[it.id], t = it.type, full = { ra: 15, rs: 13, di: 15, rl: 15, asq: 1 }[t];
  if (!sp) return { got: 0, max: full, note: 'Not answered.' };
  if (!sp.rec) return { skip: true, note: 'Not scored: this browser could not turn your speech into text' + (sp.err ? ' (' + sp.err + ')' : '') + '. Play your recording to check it yourself.' };
  var g = toks(sp.text), tr = [];
  if (t === 'asq') { var hit = it.accept.some(function (x) { return (' ' + norm(sp.text) + ' ').indexOf(' ' + norm(x) + ' ') >= 0; }); return { got: hit ? 1 : 0, max: 1, traits: [['Vocabulary', hit ? 1 : 0, 1]] }; }
  var ratio = null, pron = null;
  if (t === 'ra' || t === 'rs') {
    var tw = toks(target(it)); ratio = g.length ? align(tw, g).n / tw.length : 0;
    tr.push(['Content', t === 'ra' ? Math.round(5 * ratio) : ratio >= 0.95 ? 3 : ratio >= 0.5 ? 2 : ratio > 0.1 ? 1 : 0, t === 'ra' ? 5 : 3]);
    pron = g.length ? Math.round(5 * (sp.conf ? (sp.conf + ratio) / 2 : ratio)) : 0;
  } else {
    var ai = S.ai[it.id];
    tr.push([ai && ai.criteria ? 'Content' : 'Content (key points only)', ai && ai.criteria ? Math.max(0, Math.min(5, Math.round(+ai.criteria.Content || 0))) : keyScore(it, sp.text, 5), 5]);
    if (g.length && sp.conf) pron = Math.round(5 * sp.conf);
  }
  var fl = g.length ? fluency(sp.m, g.length) : 0;
  if (fl != null) tr.push(['Oral fluency', fl, 5]);
  if (pron != null) tr.push(['Pronunciation (rough estimate)', pron, 5]);
  if (tr[0][1] === 0) tr.forEach(function (x) { x[1] = 0; });
  return { got: sum(tr), max: sumMax(tr), traits: tr, ratio: ratio, pending: (t === 'di' || t === 'rl') && !S.ai[it.id] && !AIFAIL[it.id] && g.length >= 5 };
}
function skills() {
  var acc = { S: [0, 0], W: [0, 0], R: [0, 0], L: [0, 0] }, rows = {};
  ITEMS.forEach(function (it) {
    if (!S.done[it.sec]) return;
    var r = scoreItem(it); it._r = r; if (r.skip || !r.max) return;
    var f = r.got / r.max, sk = TY[it.type].sk, wsum = 0;
    for (var k in sk) { acc[k][0] += f * sk[k]; acc[k][1] += sk[k]; wsum += sk[k]; }
    var row = rows[it.type] || (rows[it.type] = { type: it.type, got: 0, max: 0, lost: 0, n: 0 });
    row.got += r.got; row.max += r.max; row.lost += (1 - f) * wsum; row.n++;
  });
  var out = {};
  /* a skill score shows only when its own part was taken */
  ['S', 'W', 'R', 'L'].forEach(function (k) { out[k] = S.done[k] && acc[k][1] ? Math.round(10 + 80 * acc[k][0] / acc[k][1]) : null; });
  var all = ['S', 'W', 'R', 'L'].every(function (k) { return out[k] != null; });
  out.O = all ? Math.round((out.S + out.W + out.R + out.L) / 4) : null;
  out.rows = Object.keys(rows).map(function (k) { return rows[k]; }).sort(function (a, b) { return b.lost - a.lost; });
  return out;
}

/* ---------- AI marking for writing, Describe Image and Re-tell Lecture ---------- */
function chartText(c) { return 'Line graph titled "' + c.title + '". ' + c.series.map(function (s) { return s[0] + ': ' + c.x.map(function (x, i) { return x + ' ' + s[1][i] + '%'; }).join(', '); }).join('. ') + '.'; }
function aiJobs() {
  return ITEMS.filter(function (it) {
    if (!S.done[it.sec] || S.ai[it.id] || AIFAIL[it.id]) return false;
    if (it.type === 'swt' || it.type === 'sst' || it.type === 'we') { var t = S.ans[it.id] || ''; return t.trim() && formOf(it, t) > 0; }
    if (it.type === 'di' || it.type === 'rl') { var sp = S.sp[it.id]; return sp && sp.rec && wc(sp.text) >= 5; }
    return false;
  });
}
function aiScore(it) {
  var isSp = it.type === 'di' || it.type === 'rl', sp = S.sp[it.id] || {};
  var prompt = it.type === 'swt' ? strip(it.text) : it.type === 'we' ? strip(it.text) : it.type === 'di' ? chartText(it.chart) : spoken(it);
  var metrics = isSp && sp.m ? 'Speaking time ' + sp.m.span + 's of a ' + it.rec + 's limit; pauses over 1.5s: ' + sp.m.pauses + '; longest pause ' + sp.m.longest + 's.' : '';
  return fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json', 'x-pe-key': window.PE_KEY || '' }, body: JSON.stringify({ kind: it.type, prompt: prompt, text: isSp ? sp.text : S.ans[it.id], metrics: metrics }) })
    .then(function (r) { if (!r.ok) throw new Error('score ' + r.status); return r.json(); })
    .then(function (o) { if (!o || !o.criteria) throw new Error('bad'); S.ai[it.id] = o; save(); })
    .catch(function () { AIFAIL[it.id] = 1; });
}

/* ---------- results ---------- */
var SK = { S: 'Speaking', W: 'Writing', R: 'Reading', L: 'Listening' };
function results() {
  halt(); stopTimer(); nav.classList.add('pm-hide'); lbl.textContent = 'Your results';
  draw();
  var jobs = aiJobs();
  if (jobs.length) Promise.all(jobs.map(aiScore)).then(function () { if (lbl.textContent === 'Your results') draw(); });
  function draw() {
    var sc = skills(), pend = ITEMS.some(function (it) { return it._r && it._r.pending; });
    var top = sc.rows.filter(function (r) { return r.lost > 0.05; }).slice(0, 3);
    var h = '<div class="pm-res"><div class="pm-card pt-wide"><h2>Your estimated PTE scores</h2><p class="pm-note">' + esc(user.name) + ' \u00b7 ' + esc(T.title) + '</p>' +
      '<div class="pm-bands">' + ['S', 'W', 'R', 'L'].map(function (k) { return '<div class="pm-band"><b>' + (sc[k] != null ? sc[k] : '\u2014') + '</b><span>' + SK[k] + '<br>' + (S.done[k] ? 'estimate' : 'not taken') + '</span></div>'; }).join('') +
      '<div class="pm-band all"><b>' + (sc.O != null ? sc.O : '\u2014') + '</b><span>Overall<br>' + (sc.O != null ? 'estimate' : 'take all 4 parts') + '</span></div></div>' +
      (pend ? '<p class="pm-note" id="aipend">Marking your writing and spoken descriptions\u2026 the scores above will update.</p>' : '') +
      '<p class="pm-note"><b>Estimated score, not an official Pearson score.</b> Objective questions are marked with PTE-style partial credit. Speaking is estimated from your browser\u2019s speech-to-text transcript and timing, and writing is marked by AI against PTE-style criteria. Like the real test, each task counts towards more than one skill. The overall here is the average of the four skills.</p>' +
      '<div class="pm-row"><a class="pm-btn green" id="wa" target="_blank" rel="noopener">Send my results to PrepEve on WhatsApp</a><button class="pm-btn ghost" id="mn">Test menu</button></div>' +
      '<p class="pm-note">If you would like a trainer\u2019s opinion, send your results on WhatsApp and attach your recordings in the same chat. Nothing is sent unless you do this.</p></div>';
    /* where marks were lost */
    if (sc.rows.length) {
      h += '<div class="pm-fb"><h3>Where you lost marks</h3>' + (top.length ? '<p>Practise these next:</p><ol class="pt-next">' + top.map(function (r) { return '<li><b>' + TY[r.type].name + '</b> \u2013 ' + TY[r.type].tip + '</li>'; }).join('') + '</ol>' : '<p>You did not lose any marks on the parts you took. Try the full test under time pressure next.</p>') +
        '<div class="pm-by">' + sc.rows.map(function (r) { var p = r.max ? Math.round(r.got / r.max * 100) : 0; return '<div><span>' + TY[r.type].name + '</span><b>' + fmtN(r.got) + '/' + fmtN(r.max) + '</b><i><u style="width:' + p + '%"></u></i></div>'; }).join('') + '</div>' +
        '<p class="pm-note">Sorted by marks lost, weighted by how much each question type counts towards your skill scores.</p></div>';
    }
    /* recordings */
    var recs = ITEMS.filter(function (it) { return BLOBS[it.id]; });
    if (S.done.S) {
      h += '<div class="pm-fb"><h3>Your recordings</h3><p class="pm-note">Your recordings stay on this device. They are not uploaded anywhere, and they are lost when you close or reload this page. Share or download them first if you want to keep them.</p>' +
        (recs.length ? '<div class="pm-row" style="margin-top:4px"><button class="pm-btn" id="shr">Share my recordings</button></div>' : '<p>No recordings are available in this tab. They are only kept until the page is closed or reloaded.</p>') + '</div>';
    }
    h += part('S', 'Speaking answers') + part('W', 'Writing answers') + part('R', 'Reading answers') + part('L', 'Listening answers and transcripts') + '</div>';
    screen(h);
    $('#mn').onclick = home;
    var shr = $('#shr'); if (shr) shr.onclick = shareRecs;
    var sm = 'PTE Mock ' + T.id + ' (estimate): ' + ['S', 'W', 'R', 'L'].map(function (k) { return SK[k] + ' ' + (sc[k] != null ? sc[k] : '-'); }).join(', ') + ', Overall ' + (sc.O != null ? sc.O : '-');
    $('#wa').href = WA + encodeURIComponent(waText(sc, sm, top));
    if (!S.sent && !pend) { track('done', sm); S.sent = 1; save(); }
  }
}
function fmtN(x) { return Math.round(x * 10) / 10; }
function verdict(r) { if (r.skip) return '<span class="pm-note">not scored</span>'; return '<b class="' + (r.got >= r.max ? 'ok' : r.got > 0 ? 'mid' : 'no') + '">' + fmtN(r.got) + '/' + fmtN(r.max) + '</b>'; }
function traits(r) { return r.traits ? '<div class="pm-crit">' + r.traits.map(function (x) { return '<span>' + esc(x[0]) + '</span><b>' + x[1] + '/' + x[2] + '</b>'; }).join('') + '</div>' : ''; }
function transcript(it) { return '<details class="pt-tr"><summary>Transcript of the recording</summary><p>' + script(it).map(function (l) { return esc(l[1]); }).join('</p><p>') + (it.type === 'smw' ? ' <b>[' + esc(it.missing) + ']</b>' : '') + '</p></details>'; }
function part(k, title) {
  if (!S.done[k]) return '';
  return '<details class="pm-fb"' + (k === 'R' || k === 'L' ? '' : ' open') + '><summary><b>' + title + '</b></summary>' + SEC[k].items.map(detail).join('') + '</details>';
}
function letters(arr) { return (arr || []).map(function (i) { return 'ABCDE'[i]; }).join(', ') || '\u2014'; }
function detail(it) {
  var r = it._r || scoreItem(it), a = S.ans[it.id], h = '<div class="pt-d"><div class="pt-d-h"><b>' + label(it) + '</b>' + verdict(r) + '</div>', t = it.type;
  if (r.note) h += '<p class="pm-note">' + esc(r.note) + '</p>';
  if (t === 'ra' || t === 'rs' || t === 'di' || t === 'rl' || t === 'asq') {
    var sp = S.sp[it.id] || {};
    if (t === 'ra' || t === 'rs') {
      var tw = toks(target(it)), hit = align(tw, toks(sp.text)).hit, words = (t === 'ra' ? it.text : spoken(it)).split(/\s+/), wi = 0;
      h += '<p class="pm-note">' + (t === 'ra' ? 'Text' : 'What the speaker said') + ' (words you missed are crossed out):</p><p class="pt-tgt">' + words.map(function (w) { var n = toks(w).length, miss = false; for (var q = 0; q < n; q++) if (!hit[wi + q]) miss = true; wi += n; return miss && sp.text != null ? '<s>' + esc(w) + '</s>' : esc(w); }).join(' ') + '</p>';
    }
    if (t === 'asq') h += '<p><b>Correct answer:</b> ' + esc(it.show) + '. ' + esc(it.why || '') + '</p>' + transcript(it);
    if (t === 'rl') h += transcript(it);
    if (sp.text != null) h += '<p class="pm-note">What your browser heard you say:</p><div class="pm-tr">' + (esc(sp.text) || '(nothing was heard)') + '</div>';
    if (sp.m) h += '<p class="pm-note">Speaking time ' + sp.m.span + ' s \u00b7 pauses over 1.5 s: ' + sp.m.pauses + ' \u00b7 longest pause ' + sp.m.longest + ' s</p>';
    h += traits(r);
    if (S.ai[it.id] && S.ai[it.id].feedback) h += fb(S.ai[it.id].feedback);
    if (BLOBS[it.id]) h += '<div class="pm-play"><audio controls preload="metadata" src="' + URLS[it.id] + '"></audio><a class="pm-note" download="' + fname(it) + '" href="' + URLS[it.id] + '">Download this recording</a></div>';
    if (it.model) h += '<details class="pt-tr"><summary>Sample answer</summary><p>' + esc(it.model) + '</p></details>';
    if (t === 'di' || t === 'rl') h += '<p class="pm-note">Content is ' + (S.ai[it.id] ? 'marked by AI from your transcript' : 'estimated from the key points in your transcript') + '. Pronunciation cannot be measured properly in a browser, so treat it as a rough guide.</p>';
  } else if (t === 'swt' || t === 'we' || t === 'sst') {
    h += '<div class="pm-tr pt-ans">' + (esc(a) || '(no answer)') + '</div><p class="pm-note">' + wc(a) + ' words</p>' + traits(r) + (r.zero ? '<p class="pm-note">' + r.zero + '</p>' : '');
    if (r.basic && a) h += '<p class="pm-note">' + (AIFAIL[it.id] ? 'AI marking is not available right now, so' : 'Until AI marking finishes,') + ' this is a basic estimate from form and key points only. Grammar, vocabulary and spelling are not counted.</p>';
    if (S.ai[it.id] && S.ai[it.id].feedback) h += fb(S.ai[it.id].feedback);
    if (t === 'sst') h += transcript(it);
    if (it.model) h += '<details class="pt-tr"><summary>Sample answer</summary><p>' + esc(it.model) + '</p></details>';
    if (it.tips) h += '<details class="pt-tr"><summary>What a strong essay does</summary><ul>' + it.tips.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul></details>';
  } else if (t === 'rwfib' || t === 'rfib' || t === 'lfib') {
    var key = t === 'rwfib' ? it.blanks.map(function (b) { return b.a; }) : it.a;
    var why = t === 'rwfib' ? it.blanks.map(function (b) { return b.why; }) : t === 'rfib' ? it.why : it.a.map(function (w) { return 'The speaker says \u201c' + context(spoken(it), w) + '\u201d. Spelling must be exact.'; });
    h += '<table class="pm-tbl"><tr><th>Gap</th><th>Your answer</th><th>Correct</th></tr>' + key.map(function (c, i) { var y = (a || [])[i] || ''; var ok = norm(y) === norm(c); return '<tr><td>' + (i + 1) + '</td><td class="' + (ok ? 'ok' : 'no') + '">' + (esc(y) || '\u2014') + '</td><td>' + esc(c) + '</td></tr><tr class="pm-why"><td></td><td colspan="2">' + esc(why[i] || '') + '</td></tr>'; }).join('') + '</table>';
    if (t === 'lfib') h += transcript(it);
  } else if (t === 'ro') {
    var o = a || it.start;
    h += '<div class="pt-cols"><div><p class="pm-note">Your order</p><ol>' + o.map(function (p) { return '<li>' + esc(it.paras[p]) + '</li>'; }).join('') + '</ol></div><div><p class="pm-note">Correct order</p><ol>' + it.paras.map(function (p) { return '<li>' + esc(p) + '</li>'; }).join('') + '</ol></div></div><p>' + esc(it.why) + '</p><p class="pm-note">One mark for each pair of sentences that are next to each other in the right order.</p>';
  } else if (t === 'hiw') {
    var tk = hiwTokens(it.text), sel = a || [];
    h += '<p class="pt-text pt-hiw-r">' + tk.map(function (x) { var s = sel.indexOf(x.i) >= 0; return x.err ? '<span class="' + (s ? 'ok' : 'no') + '" title="The speaker said: ' + esc(x.say) + '">' + esc(x.show) + ' <small>(' + esc(x.say) + ')</small></span>' : s ? '<s class="no">' + esc(x.show) + '</s>' : esc(x.show); }).join(' ') + '</p><p class="pm-note">Green: wrong words you found. Red: wrong words you missed, or words you tapped that were correct (crossed out). The word in brackets is what the speaker said.</p><p>' + esc(it.why) + '</p>' + transcript(it);
  } else if (t === 'wfd') {
    var sent = spoken(it);
    h += '<p><b>Your answer:</b> ' + (esc(a) || '\u2014') + '</p><p><b>Correct:</b> ' + esc(sent) + '</p><p class="pm-note">One mark for every correct word, spelled correctly. Word order, capital letters and punctuation do not change the mark.</p>';
  } else {
    h += '<p>' + esc(it.q) + '</p><p><b>Your answer:</b> ' + letters(a) + ' \u00b7 <b>Correct:</b> ' + letters(it.a) + '</p><ol type="A" class="pt-ol">' + it.o.map(function (x, i) { return '<li' + (it.a.indexOf(i) >= 0 ? ' class="ok"' : '') + '>' + esc(x) + '</li>'; }).join('') + '</ol><p>' + esc(it.why) + '</p>' + (t === 'mcm' || t === 'lmcm' ? '<p class="pm-note">One mark for each correct choice, minus one for each wrong choice (never below zero).</p>' : '') + (t === 'lmcm' || t === 'lmcs' || t === 'hcs' || t === 'smw' ? transcript(it) : '');
  }
  return h + '</div>';
}
function context(text, w) { var ws = text.split(/\s+/), i = ws.map(norm).indexOf(norm(w)); if (i < 0) return w; return ws.slice(Math.max(0, i - 4), i + 2).join(' '); }
function fb(list) { return list && list.length ? '<ul class="pt-fbl">' + list.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : ''; }
function fname(it) { var b = BLOBS[it.id], ext = /mp4|aac|m4a/.test(b && b.type || '') ? 'm4a' : /ogg/.test(b && b.type || '') ? 'ogg' : 'webm'; return 'PTE-mock-' + T.id + '-' + label(it).replace(/[^A-Za-z0-9]+/g, '-') + '.' + ext; }
function shareRecs() {
  var list = ITEMS.filter(function (it) { return BLOBS[it.id]; });
  var files = []; try { files = list.map(function (it) { return new File([BLOBS[it.id]], fname(it), { type: BLOBS[it.id].type || 'audio/webm' }); }); } catch (e) { files = []; }
  if (files.length && navigator.canShare && navigator.share && navigator.canShare({ files: files })) {
    navigator.share({ files: files, title: 'My PTE mock test recordings', text: 'My speaking recordings from ' + T.title }).catch(function () {});
    return;
  }
  list.forEach(function (it, i) { setTimeout(function () { var a = document.createElement('a'); a.href = URLS[it.id]; a.download = fname(it); document.body.appendChild(a); a.click(); a.remove(); }, i * 400); });
  var b = $('#shr'); if (b) b.insertAdjacentHTML('afterend', '<p class="pm-note">Your browser cannot share files directly, so the recordings are downloading instead. If some do not appear, use the download link under each answer.</p>');
}
function waText(sc, sm, top) {
  var done = ORDER.filter(function (k) { return S.done[k]; }).map(function (k) { return SEC[k].name; });
  var m = 'Hi PrepEve! I took ' + T.title + ' (' + (done.length === 4 ? 'full test' : done.join(', ')) + ').\n' + sm + ' (not an official Pearson score)';
  if (top.length) m += '\nLost most marks in: ' + top.map(function (r) { return TY[r.type].name; }).join(', ');
  if (S.done.S) {
    m += '\n\nSpeaking (browser transcripts):';
    SEC.S.items.forEach(function (it) { var sp = S.sp[it.id]; m += '\n- ' + label(it) + ': ' + (sp ? (sp.text ? '"' + sp.text.slice(0, 320) + '"' : '(nothing heard)') : '(not answered)'); });
  }
  if (S.done.W) { m += '\n\nSummarize Written Text:\n' + String(S.ans.swt1 || '(no answer)').slice(0, 600) + '\n\nEssay:\n' + String(S.ans.we1 || '(no answer)').slice(0, 1700); }
  if (S.done.L) m += '\n\nSummarize Spoken Text:\n' + String(S.ans.sst1 || '(no answer)').slice(0, 700);
  if (ITEMS.some(function (it) { return BLOBS[it.id]; })) m += '\n\nI will attach my speaking recordings in this chat.';
  return m.slice(0, 5000);
}

/* ---------- lead tracking (public launch only) ---------- */
function track(stage, sm) {
  if (PRIVATE || !user.phone) return;
  var band = stage === 'start' ? 'Started PTE mock ' + T.id : sm;
  var url = SHEET + '?name=' + encodeURIComponent(user.name) + '&phone=' + encodeURIComponent(user.phone) + '&band=' + encodeURIComponent(band) + '&source=' + encodeURIComponent('pte-mock-test-' + T.id) + '&t=' + Date.now();
  try { fetch(url, { method: 'GET', mode: 'no-cors', keepalive: true }).catch(function () {}); } catch (e) {}
  if (typeof window.gtag === 'function') window.gtag('event', stage === 'start' ? 'mock_test_start' : 'mock_test_complete', { test_id: 'pte-' + T.id });
}

window.addEventListener('beforeunload', function (e) { if (S.cur || Object.keys(BLOBS).length) { e.preventDefault(); e.returnValue = ''; } });
home();
}
})();
