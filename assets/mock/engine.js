/* PrepEve IELTS mock test engine */
(function () {
'use strict';
var T = window.PE_TEST, $ = function (s, r) { return (r || document).querySelector(s); };
var SHEET = 'https://script.google.com/macros/s/AKfycbxV6D1QlPWjlPg7QNH4RBQb3PoyisOElpEaKW_mbFkVkyeBfIJKPi7eiGfO42jUSTYLzg/exec';
var WA = 'https://wa.me/919877714284?text=';
var KEY = 'pe_mock_' + T.id;
var user = {}; try { user = JSON.parse(localStorage.getItem('pe_mock_user') || '{}'); } catch (e) {}
if (!user.name && !/[?&]preview=1/.test(location.search)) { location.href = '/ielts-mock-test?need=1'; return; }
if (!user.name) user = { name: 'Preview', phone: '' };

var S = { module: '', sec: '', ans: { L: {}, R: {} }, flag: {}, writing: { t1: '', t2: '' }, speak: [], done: {}, left: {}, results: {} };
try { var saved = JSON.parse(localStorage.getItem(KEY) || 'null'); if (saved && saved.module) S = saved; } catch (e) {}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

var main = $('#pm-main'), nav = $('#pm-nav'), timerEl = $('#pm-timer'), secEl = $('#pm-sec');
$('#pm-cand').textContent = 'Candidate: ' + user.name;
function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

/* ---------- timer ---------- */
var tick = null;
function startTimer(sec, secs, onEnd) {
  clearInterval(tick);
  if (S.left[sec] == null) S.left[sec] = secs;
  function draw() { var s = Math.max(0, S.left[sec]); timerEl.textContent = Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); timerEl.classList.toggle('low', s <= 300); }
  draw();
  tick = setInterval(function () { S.left[sec]--; draw(); if (S.left[sec] % 10 === 0) save(); if (S.left[sec] <= 0) { clearInterval(tick); onEnd(); } }, 1000);
}
function stopTimer() { clearInterval(tick); timerEl.textContent = ''; timerEl.classList.remove('low'); }

/* ---------- band tables ---------- */
function bandFrom(raw, table) { for (var i = 0; i < table.length; i++) if (raw >= table[i][0]) return table[i][1]; return raw >= 1 ? 2.5 : 0; }
var L_TAB = [[39,9],[37,8.5],[35,8],[32,7.5],[30,7],[26,6.5],[23,6],[18,5.5],[16,5],[13,4.5],[10,4],[8,3.5],[6,3],[4,2.5]];
var RA_TAB = [[39,9],[37,8.5],[35,8],[33,7.5],[30,7],[27,6.5],[23,6],[19,5.5],[15,5],[13,4.5],[10,4],[8,3.5],[6,3],[4,2.5]];
var RG_TAB = [[40,9],[39,8.5],[37,8],[36,7.5],[34,7],[32,6.5],[30,6],[27,5.5],[23,5],[19,4.5],[15,4],[12,3.5],[9,3],[6,2.5]];
function roundOverall(x) { var f = Math.floor(x), d = x - f; return d < 0.25 ? f : d < 0.75 ? f + 0.5 : f + 1; }

/* ---------- answer checking ---------- */
function norm(v) { return String(v || '').toLowerCase().replace(/[\u2019']/g, "'").replace(/[^a-z0-9'. ]+/g, ' ').replace(/\s+/g, ' ').trim(); }
function isRight(given, correct) {
  if (Array.isArray(correct)) { var g = norm(given); return correct.some(function (c) { return norm(c) === g || norm(c).replace(/^(the|a|an) /, '') === g.replace(/^(the|a|an) /, ''); }); }
  return String(given || '').toUpperCase() === String(correct).toUpperCase();
}

/* ---------- question rendering ---------- */
function renderGroup(g, store) {
  var h = '<div class="pm-g"><p class="ins">Questions ' + g.from + (g.to > g.from ? '\u2013' + g.to : '') + '. ' + g.instructions + '</p>';
  function v(n) { return store[n] || ''; }
  if (g.type === 'gap') {
    h += g.html.replace(/\[\[(\d+)\]\]/g, function (m, n) { return '<input class="pm-in" data-q="' + n + '" placeholder="' + n + '" value="' + esc(v(n)) + '" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Question ' + n + '">'; });
  } else if (g.type === 'mcq') {
    g.items.forEach(function (it) {
      h += '<div class="pm-q" id="q' + it.n + '"><span class="qn">' + it.n + '</span>' + it.q + '<div class="opts">';
      it.o.forEach(function (o, i) { var L = 'ABCD'[i]; h += '<label><input type="radio" name="q' + it.n + '" data-q="' + it.n + '" value="' + L + '"' + (v(it.n) === L ? ' checked' : '') + '> <b>' + L + '</b>&nbsp;' + o + '</label>'; });
      h += '</div></div>';
    });
  } else {
    var opts = g.type === 'tfng' ? (g.yn ? ['YES', 'NO', 'NOT GIVEN'] : ['TRUE', 'FALSE', 'NOT GIVEN'])
      : g.type === 'headings' ? g.list.map(function (x) { return x.split(/\s+/)[0]; }) : g.letters.split('');
    if (g.box) h += '<div class="pm-box">' + g.box.map(function (b) { return '<div>' + b + '</div>'; }).join('') + '</div>';
    if (g.list) h += '<div class="pm-box"><b>List of headings</b>' + g.list.map(function (b) { return '<div>' + b + '</div>'; }).join('') + '</div>';
    g.items.forEach(function (it) {
      h += '<div class="pm-q" id="q' + it.n + '"><span class="qn">' + it.n + '</span>' + it.q + ' <select class="pm-sel" data-q="' + it.n + '" aria-label="Question ' + it.n + '"><option value=""></option>' +
        opts.map(function (o) { return '<option' + (v(it.n) === o ? ' selected' : '') + '>' + o + '</option>'; }).join('') + '</select></div>';
    });
  }
  return h + '</div>';
}
function bindInputs(root, store, from, to) {
  root.addEventListener('input', function (e) { var q = e.target.getAttribute('data-q'); if (!q) return; store[q] = e.target.value; save(); drawNav(from, to, store); });
  root.addEventListener('change', function (e) { var q = e.target.getAttribute('data-q'); if (!q) return; store[q] = e.target.value; save(); drawNav(from, to, store); });
}
function drawNav(from, to, store, extra) {
  var h = '<div class="pm-nums">';
  for (var n = from; n <= to; n++) h += '<button type="button" data-go="' + n + '" class="' + (store[n] ? 'ans ' : '') + (S.flag[S.sec + n] ? 'flag' : '') + '">' + n + '</button>';
  nav.innerHTML = h + '</div>' + (extra || '');
  nav.classList.remove('pm-hide');
}
nav.addEventListener('click', function (e) {
  var n = e.target.getAttribute('data-go'); if (!n) return;
  if (S.sec === 'L' || S.sec === 'R') { var part = findPart(+n); if (part !== curPart) showPart(part); }
  var el = document.querySelector('[data-q="' + n + '"]'); if (el) { el.scrollIntoView({ block: 'center', behavior: 'smooth' }); setTimeout(function () { el.focus(); }, 300); }
});
nav.addEventListener('dblclick', function (e) { var n = e.target.getAttribute('data-go'); if (!n) return; S.flag[S.sec + n] = !S.flag[S.sec + n]; e.target.classList.toggle('flag'); save(); });

/* ---------- speech (examiner voice) ---------- */
var synth = window.speechSynthesis, voices = [];
function loadVoices() { voices = synth ? synth.getVoices() : []; }
if (synth) { loadVoices(); synth.onvoiceschanged = loadVoices; }
function pickVoice(g) {
  var en = voices.filter(function (v) { return /^en[-_]GB/i.test(v.lang); }); if (!en.length) en = voices.filter(function (v) { return /^en/i.test(v.lang); });
  var fem = /female|libby|sonia|serena|kate|hazel|susan|stephanie|fiona|karen|moira|tessa|zira|samantha/i, mal = /male|ryan|daniel|george|arthur|oliver|thomas|rishi|alex|fred|david|mark/i;
  var pick = en.filter(function (v) { return g === 'F' ? fem.test(v.name) && !/\bmale/i.test(v.name.replace(/female/i, '')) : mal.test(v.name) && !/female/i.test(v.name); });
  return pick[0] || en[g === 'F' ? 0 : Math.min(1, en.length - 1)] || null;
}
function say(text, g) {
  return new Promise(function (res) {
    if (!synth) return res();
    var parts = String(text).match(/[^.!?]+[.!?]*\s*/g) || [text], i = 0;
    (function next() {
      if (stopAudio || i >= parts.length) return res();
      var u = new SpeechSynthesisUtterance(parts[i++].trim()), vo = pickVoice(g);
      if (vo) u.voice = vo; u.lang = vo ? vo.lang : 'en-GB'; u.rate = 0.95; u.pitch = g === 'F' ? 1.05 : 0.9;
      u.onend = u.onerror = next; synth.speak(u);
    })();
  });
}
var stopAudio = false;
/* recorded audio: one shared element, unlocked by the first click (needed on iPhone) */
var player = new Audio(); player.preload = 'auto';
function unlockAudio() { try { player.src = '/assets/mock/audio/silence.mp3'; var p = player.play(); if (p) p.catch(function () {}); } catch (e) {} }
function play(name, fallbackText, g) {
  if (!T.audio) return say(fallbackText, g);
  return new Promise(function (res) {
    if (stopAudio) return res();
    var done = false; function end() { if (done) return; done = true; player.onended = player.onerror = null; res(); }
    player.onended = end;
    player.onerror = function () { if (done) return; done = true; say(fallbackText, g).then(res); };
    player.src = T.audio + name + '.mp3';
    var p = player.play(); if (p) p.catch(function () { if (!done) { done = true; say(fallbackText, g).then(res); } });
  });
}
function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

/* ---------- screens ---------- */
function screen(html) { main.innerHTML = html; window.scrollTo(0, 0); }

function home() {
  stopTimer(); nav.classList.add('pm-hide'); secEl.textContent = T.title;
  var secs = [['L', 'Listening', '~30 min, 40 questions'], ['R', 'Reading', '60 min, 40 questions'], ['W', 'Writing', '60 min, 2 tasks'], ['S', 'Speaking', '11\u201314 min, 3 parts']];
  var next = secs.filter(function (s) { return !S.done[s[0]]; })[0], any = Object.keys(S.done).length;
  screen('<div class="pm-card"><h1>' + T.title + '</h1><p>This test follows the real computer-delivered IELTS: same sections, question types, timings and word limits. Take the full test in one sitting, or practise just one section.</p>' +
    (S.module ? '<p><b>Module:</b> ' + (S.module === 'A' ? 'Academic' : 'General Training') + '</p>' :
    '<div class="pm-choice"><label><input type="radio" name="mod" value="A"> <span><b>Academic</b><br><span class="pm-note">For study abroad and professional registration</span></span></label><label><input type="radio" name="mod" value="G"> <span><b>General Training</b><br><span class="pm-note">For Canada PR, migration and work</span></span></label></div>') +
    '<div class="pm-choice pm-secs">' + secs.map(function (s) { var d = S.done[s[0]]; return '<div class="pm-sec"><span class="pm-sec-i">' + (d ? '\u2705' : '\u25cb') + '</span><span class="pm-sec-t"><b>' + s[1] + '</b><br><span class="pm-note">' + s[2] + '</span></span><button type="button" class="pm-btn ' + (d ? 'ghost' : '') + ' pm-sm" data-sec="' + s[0] + '">' + (d ? 'Redo' : 'Practise') + '</button></div>'; }).join('') + '</div>' +
    '<div class="pm-row">' + (next ? '<button class="pm-btn" id="go">' + (any ? 'Continue full test: ' : 'Start full test: ') + next[1] + '</button>' : '') +
    (any ? '<button class="pm-btn ' + (next ? 'ghost' : '') + '" id="res">See my band scores</button><button class="pm-btn ghost" id="reset">Start again</button>' : '') + '</div>' +
    '<p class="pm-note" style="margin-top:16px">Listening and Speaking use your speakers and microphone. Use Google Chrome on a laptop or Android phone for the best experience.</p></div>');
  var run = { L: listening, R: reading, W: writing, S: speaking };
  function ready() {
    if (S.module) return true;
    var m = document.querySelector('input[name=mod]:checked'); if (!m) { alert('Please choose Academic or General Training first.'); return false; }
    S.module = m.value; save(); track('start'); return true;
  }
  function redo(k) {
    delete S.done[k]; S.results.sent = 0; delete S.results[k];
    if (k === 'L') { S.ans.L = {}; delete S.left.Lr; }
    if (k === 'R') { S.ans.R = {}; delete S.left.R; }
    if (k === 'W') { S.writing = { t1: '', t2: '' }; delete S.left.W; }
    if (k === 'S') S.speak = [];
    save();
  }
  [].forEach.call(document.querySelectorAll('[data-sec]'), function (b) { b.onclick = function () {
    var k = b.getAttribute('data-sec'); if (!ready()) return;
    if (S.done[k]) { if (!confirm('Redo this section? Your earlier answers for it will be cleared.')) return; redo(k); }
    run[k]();
  }; });
  var go = $('#go'), rs = $('#reset'), re = $('#res');
  if (go) go.onclick = function () { if (ready()) run[next[0]](); };
  if (rs) rs.onclick = function () { if (confirm('Delete your answers and start again?')) { localStorage.removeItem(KEY); location.reload(); } };
  if (re) re.onclick = results;
}

/* ---------- Listening ---------- */
var curPart = 0, curParts = null;
function findPart(n) { for (var i = 0; i < curParts.length; i++) { var g = curParts[i].groups; if (n >= g[0].from && n <= g[g.length - 1].to) return i; } return 0; }
function showPart(i) {
  curPart = i;
  [].forEach.call(document.querySelectorAll('.pm-part'), function (el, k) { el.classList.toggle('pm-hide', k !== i); });
  [].forEach.call(document.querySelectorAll('.pm-tabs button'), function (b, k) { b.classList.toggle('on', k === i); });
}
function listening() {
  S.sec = 'L'; save(); secEl.textContent = 'Listening'; curParts = T.listening.parts; stopAudio = false;
  if (!synth && !T.audio) { screen('<div class="pm-card"><h2>Audio is not supported in this browser</h2><p>Please open this test in Google Chrome to take the Listening section.</p></div>'); return; }
  unlockAudio();
  var h = '<div class="pm-audio" id="aud"><span class="dot"></span><span id="audtx">Get ready. The recording will start shortly.</span></div><div class="pm-tabs">' +
    curParts.map(function (p, i) { return '<button type="button" data-p="' + i + '">' + p.title + '</button>'; }).join('') + '</div>';
  curParts.forEach(function (p, i) { h += '<div class="pm-part"><h3>' + p.title + '</h3>' + p.groups.map(function (g) { return renderGroup(g, S.ans.L); }).join('') + '</div>'; });
  h += '<div class="pm-row"><button class="pm-btn ghost pm-hide" id="lfin">Submit Listening</button></div>';
  screen(h); showPart(0); bindInputs(main, S.ans.L, 1, 40); drawNav(1, 40, S.ans.L);
  main.querySelector('.pm-tabs').onclick = function (e) { var p = e.target.getAttribute('data-p'); if (p != null) showPart(+p); };
  $('#lfin').onclick = function () { if (confirm('Submit your Listening answers?')) finishL(); };
  timerEl.textContent = 'Audio';
  (async function () {
    await wait(800);
    await play('narr0', 'You will hear a number of different recordings and you will have to answer questions on what you hear. You will hear each recording once only. At the end of the test, you will have two minutes to check your answers.', 'M');
    for (var i = 0; i < curParts.length && !stopAudio; i++) {
      var p = curParts[i]; showPart(i);
      $('#audtx').textContent = p.title + ': read the questions (30 seconds)';
      await play('narr' + (1 + 2 * i), p.intro, 'M'); await wait(30000);
      $('#audtx').textContent = p.title + ': recording playing. Answer as you listen.';
      if (T.audio) await play('part' + (i + 1), p.script.map(function (x) { return x[1]; }).join(' '), 'M');
      else for (var k = 0; k < p.script.length && !stopAudio; k++) await say(p.script[k][1], p.script[k][0]);
      await play('narr' + (2 + 2 * i), 'That is the end of ' + p.title + '.', 'M');
      if (i < curParts.length - 1) { $('#audtx').textContent = 'Check your answers for ' + p.title + ' (20 seconds)'; await wait(20000); }
    }
    if (stopAudio) return;
    await play('narr9', 'That is the end of the listening test. You now have two minutes to check your answers.', 'M');
    $('#aud').innerHTML = '<span>\u23f1 Recording finished. You have 2 minutes to check your answers.</span>';
    $('#lfin').classList.remove('pm-hide');
    startTimer('Lr', 120, finishL);
  })();
}
function finishL() { stopAudio = true; if (synth) synth.cancel(); try { player.pause(); } catch (e) {} stopTimer(); S.done.L = 1; save(); home(); }

/* ---------- Reading ---------- */
function reading() {
  S.sec = 'R'; save(); secEl.textContent = 'Reading';
  var R = S.module === 'A' ? T.readingA : T.readingG; curParts = R.passages;
  var h = '<div class="pm-tabs">' + R.passages.map(function (p, i) { return '<button type="button" data-p="' + i + '">' + p.title + '</button>'; }).join('') + '</div>';
  R.passages.forEach(function (p) {
    h += '<div class="pm-part pm-split"><div><div class="pm-pass"><h3>' + p.heading + '</h3>' + p.text + '</div></div><div>' + p.groups.map(function (g) { return renderGroup(g, S.ans.R); }).join('') + '</div></div>';
  });
  h += '<div class="pm-row"><button class="pm-btn ghost" id="rfin">Submit Reading</button></div>';
  screen(h); showPart(0); bindInputs(main, S.ans.R, 1, 40); drawNav(1, 40, S.ans.R);
  main.querySelector('.pm-tabs').onclick = function (e) { var p = e.target.getAttribute('data-p'); if (p != null) { showPart(+p); window.scrollTo(0, 0); } };
  $('#rfin').onclick = function () { if (confirm('Submit your Reading answers? You cannot come back.')) finishR(); };
  startTimer('R', 3600, finishR);
}
function finishR() { stopTimer(); S.done.R = 1; save(); home(); }

/* ---------- Writing ---------- */
function chartSVG(c) {
  var W = 520, H = 300, pad = 40, cols = ['#1A56DB', '#16A34A', '#F59E0B', '#DC2626'], gw = (W - pad * 2) / c.years.length, bw = gw / (c.series.length + 1);
  var s = '<svg class="pm-chart" viewBox="0 0 ' + W + ' ' + (H + 50) + '" role="img" aria-label="' + c.title + '"><text x="' + W / 2 + '" y="18" text-anchor="middle" font-size="14" font-weight="700">' + c.title + '</text>';
  for (var y = 0; y <= 100; y += 20) { var yy = H - (H - pad) * y / 100; s += '<line x1="' + pad + '" x2="' + (W - 10) + '" y1="' + yy + '" y2="' + yy + '" stroke="#E2E8F0"/><text x="' + (pad - 6) + '" y="' + (yy + 4) + '" font-size="11" text-anchor="end">' + y + '</text>'; }
  c.years.forEach(function (yr, i) {
    c.series.forEach(function (se, k) { var v = se[1][i], bh = (H - pad) * v / 100, x = pad + i * gw + bw * (k + 0.5); s += '<rect x="' + x + '" y="' + (H - bh) + '" width="' + (bw - 3) + '" height="' + bh + '" fill="' + cols[k] + '"/>'; });
    s += '<text x="' + (pad + i * gw + gw / 2) + '" y="' + (H + 16) + '" font-size="12" text-anchor="middle">' + yr + '</text>';
  });
  c.series.forEach(function (se, k) { s += '<rect x="' + (pad + k * 115) + '" y="' + (H + 30) + '" width="12" height="12" fill="' + cols[k] + '"/><text x="' + (pad + k * 115 + 16) + '" y="' + (H + 40) + '" font-size="12">' + se[0] + '</text>'; });
  return s + '</svg>';
}
function wc(t) { return (t.trim().match(/\S+/g) || []).length; }
function writing() {
  S.sec = 'W'; save(); secEl.textContent = 'Writing'; nav.classList.add('pm-hide');
  var W = S.module === 'A' ? T.writing.academic : T.writing.gt, cur = 't1';
  screen('<div class="pm-tabs"><button type="button" data-t="t1" class="on">Task 1</button><button type="button" data-t="t2">Task 2</button></div><div class="pm-wr"><div class="pm-pass" id="wp"></div><div><textarea class="pm-ta" id="wta" spellcheck="false" autocomplete="off" autocorrect="off" autocapitalize="off" aria-label="Your answer"></textarea><div class="pm-wc" id="wwc"></div></div></div><p class="pm-note">Spell-check is turned off, as in the real computer-delivered test. Spend about 20 minutes on Task 1 and 40 minutes on Task 2.</p><div class="pm-row"><button class="pm-btn ghost" id="wfin">Submit Writing</button></div>');
  var ta = $('#wta');
  function show(t) {
    cur = t; [].forEach.call(document.querySelectorAll('.pm-tabs button'), function (b) { b.classList.toggle('on', b.getAttribute('data-t') === t); });
    $('#wp').innerHTML = '<h3>Writing ' + (t === 't1' ? 'Task 1' : 'Task 2') + '</h3><p class="pm-note">You should spend about ' + (t === 't1' ? '20' : '40') + ' minutes on this task.</p><div>' + W[t].prompt + '</div>' + (W[t].chart ? '<div style="margin-top:12px">' + chartSVG(W[t].chart) + '</div>' : '');
    ta.value = S.writing[t]; upd();
  }
  function upd() { var n = wc(ta.value), min = cur === 't1' ? 150 : 250; $('#wwc').textContent = 'Words: ' + n + (n < min ? '  (at least ' + min + ' needed)' : ''); }
  ta.oninput = function () { S.writing[cur] = ta.value; upd(); save(); };
  ta.onpaste = function (e) { e.preventDefault(); };
  main.querySelector('.pm-tabs').onclick = function (e) { var t = e.target.getAttribute('data-t'); if (t) show(t); };
  $('#wfin').onclick = function () { if (confirm('Submit your Writing? You cannot come back.')) finishW(); };
  show('t1'); startTimer('W', 3600, finishW);
}
function finishW() { stopTimer(); S.done.W = 1; save(); home(); }

/* ---------- Speaking ---------- */
var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
function record(maxSec, label) {
  return new Promise(function (res) {
    var box = $('#srec'), tx = '', rec = null, mr = null, stream = null, left = maxSec, done = false, iv;
    var ac = null, meter = null, t0 = Date.now(), speakMs = 0, started = false, silent = 0, pauses = 0, longest = 0, floor = null, lastVoice = 0;
    box.className = 'pm-rec'; box.innerHTML = '<span class="pm-audio" style="margin:0;background:none;border:0;padding:0"><span class="dot"></span></span><b>Recording: ' + label + '</b><span id="sleft"></span><button class="pm-btn ghost" id="snext" style="min-height:40px">I have finished</button><div class="pm-tr" id="stx" style="flex-basis:100%">(Your words will appear here as you speak.)</div>';
    function fin() {
      if (done) return; done = true; clearInterval(iv);
      try { rec && rec.stop(); } catch (e) {} try { mr && mr.state !== 'inactive' && mr.stop(); } catch (e) {}
      clearInterval(meter); try { ac && ac.close(); } catch (e) {}
      if (stream) stream.getTracks().forEach(function (t) { t.stop(); });
      box.className = 'pm-rec off'; box.innerHTML = '<span class="pm-note">Answer saved.</span>';
      var m = ac ? { speak: Math.round(speakMs / 1000), span: Math.round((lastVoice || Date.now()) - t0) / 1000 | 0, pauses: pauses, longest: Math.round(longest / 100) / 10 } : null;
      setTimeout(function () { res({ text: tx.trim(), m: m }); }, 400);
    }
    $('#snext').onclick = fin;
    iv = setInterval(function () { left--; var el = $('#sleft'); if (el) el.textContent = ' ' + Math.floor(left / 60) + ':' + ('0' + left % 60).slice(-2); if (left <= 0) fin(); }, 1000);
    if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) navigator.mediaDevices.getUserMedia({ audio: true }).then(function (s) {
      stream = s; try { mr = new MediaRecorder(s); mr.start(); } catch (e) {}
      try {
        ac = new (window.AudioContext || window.webkitAudioContext)(); var an = ac.createAnalyser(); an.fftSize = 1024; ac.createMediaStreamSource(s).connect(an); var buf = new Float32Array(an.fftSize);
        meter = setInterval(function () {
          an.getFloatTimeDomainData(buf); var sum = 0; for (var i = 0; i < buf.length; i++) sum += buf[i] * buf[i]; var rms = Math.sqrt(sum / buf.length);
          if (floor === null || rms < floor) floor = rms; else floor += (rms - floor) * 0.004;
          if (rms > Math.max(0.012, floor * 3)) { speakMs += 100; if (started && silent >= 1500) { pauses++; longest = Math.max(longest, silent); } silent = 0; started = true; lastVoice = Date.now(); }
          else if (started) silent += 100;
        }, 100);
      } catch (e) {}
    }).catch(function () {});
    if (Rec) {
      var finalTx = '';
      rec = new Rec(); rec.lang = 'en-IN'; rec.continuous = true; rec.interimResults = true;
      rec.onresult = function (e) { var interim = ''; for (var i = e.resultIndex; i < e.results.length; i++) { if (e.results[i].isFinal) finalTx += e.results[i][0].transcript + ' '; else interim += e.results[i][0].transcript; } tx = finalTx + interim; var el = $('#stx'); if (el) el.textContent = tx; };
      rec.onend = function () { if (!done) try { rec.start(); } catch (e) {} };
      try { rec.start(); } catch (e) {}
    } else { $('#stx').textContent = 'Live transcription needs Google Chrome. Your answer is still recorded for your trainer.'; }
  });
}
function speaking() {
  S.sec = 'S'; save(); secEl.textContent = 'Speaking'; nav.classList.add('pm-hide'); stopTimer(); stopAudio = false; S.speak = [];
  var SP = T.speaking;
  screen('<div class="pm-card"><h2 id="sh">Speaking test</h2><p id="sq">The examiner will ask you questions. Answer out loud, as you would in the real test. Allow microphone access when your browser asks.</p><div id="scue"></div><div id="srec" class="pm-rec off"><span class="pm-note">Waiting for the examiner\u2026</span></div><div class="pm-row"><button class="pm-btn" id="sstart">Start Speaking test</button></div></div>');
  $('#sstart').onclick = async function () {
    this.remove(); unlockAudio();
    async function ask(part, q, sec, clip) { $('#sh').textContent = part; $('#sq').textContent = q; await play(clip, q, 'F'); var t = await record(sec, part); S.speak.push({ part: part, q: q, a: t.text, m: t.m }); save(); }
    await play('exam0', 'Good morning. My name is Sarah, and I will be your examiner today. In the first part, I would like to ask you some questions about yourself.', 'F');
    for (var i = 0; i < SP.part1.length; i++) await ask('Part 1', SP.part1[i], 40, 'exam' + (1 + i));
    $('#sh').textContent = 'Part 2'; $('#sq').textContent = 'You will have one minute to prepare. You can make notes. Then talk for one to two minutes.';
    $('#scue').innerHTML = '<div class="pm-cue"><b>' + SP.part2.card + '</b><p>You should say:</p><ul>' + SP.part2.points.map(function (p) { return '<li>' + p + '</li>'; }).join('') + '</ul><p>' + SP.part2.last + '</p><textarea class="pm-ta" style="min-height:110px" placeholder="Your notes (1 minute)"></textarea></div>';
    await play('exam6', 'Now I am going to give you a topic, and I would like you to talk about it for one to two minutes. You have one minute to think about what you are going to say. ' + SP.part2.card, 'F');
    var p = 60; $('#srec').className = 'pm-rec off'; $('#srec').innerHTML = '<b>Preparation time: <span id="prep">1:00</span></b>';
    await new Promise(function (r) { var iv = setInterval(function () { p--; var el = $('#prep'); if (el) el.textContent = '0:' + ('0' + p).slice(-2); if (p <= 0) { clearInterval(iv); r(); } }, 1000); });
    await play('exam7', 'All right. Remember you have one to two minutes. Please start speaking now.', 'F');
    var t2 = await record(120, 'Part 2 (up to 2 minutes)'); S.speak.push({ part: 'Part 2', q: SP.part2.card, a: t2.text, m: t2.m }); save();
    $('#scue').innerHTML = '';
    await play('exam8', 'Thank you. We have been talking about ' + (SP.topic || 'this topic') + '. I would like to discuss this topic with you a little more.', 'F');
    for (var j = 0; j < SP.part3.length; j++) await ask('Part 3', SP.part3[j], 60, 'exam' + (9 + j));
    await play('exam13', 'Thank you. That is the end of the speaking test.', 'F');
    S.done.S = 1; save(); home();
  };
}

/* ---------- AI scoring ---------- */
function fluency() {
  var ms = S.speak.filter(function (x) { return x.m; }); if (!ms.length) return { txt: '', html: '' };
  var sp = 0, span = 0, words = 0, pauses = 0, longest = 0, p2 = 0;
  ms.forEach(function (x) { sp += x.m.speak; span += x.m.span; words += wc(x.a || ''); pauses += x.m.pauses; longest = Math.max(longest, x.m.longest); if (x.part === 'Part 2') p2 = x.m.span; });
  var wpm = span >= 20 ? Math.round(words / (span / 60)) : 0, ppm = span ? Math.round(pauses / (span / 60) * 10) / 10 : 0;
  var ok = wpm >= 40 && wpm <= 260;
  var txt = 'Total speaking time ' + span + 's; speech rate ' + (ok ? 'about ' + wpm + ' words per minute' : 'could not be measured reliably') + '; pauses longer than 1.5s: ' + pauses + ' (' + ppm + ' per minute of speech); longest pause ' + longest + 's; Part 2 long turn: ' + p2 + 's of speech (target 60-120s).';
  var html = '<div class="pm-crit" style="margin-top:12px"><span>Speech rate</span><b>' + (ok ? wpm + ' words/min' : 'not measured') + '</b><span>Long pauses (over 1.5 s)</span><b>' + pauses + '</b><span>Longest pause</span><b>' + longest + ' s</b><span>Part 2 speaking time</span><b>' + Math.floor(p2 / 60) + ':' + ('0' + p2 % 60).slice(-2) + '</b></div><p class="pm-note">Measured from your recording. A natural rate in IELTS is usually 110\u2013160 words per minute with few long pauses.</p>';
  return { txt: txt, html: html };
}
function aiScore(kind, prompt, text, metrics) {
  return fetch('/api/ielts-score', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ kind: kind, module: S.module, prompt: prompt.replace(/<[^>]+>/g, ' '), text: text, metrics: metrics || '' }) })
    .then(function (r) { if (!r.ok) throw new Error('score ' + r.status); return r.json(); });
}

/* ---------- Results ---------- */
function results() {
  stopTimer(); nav.classList.add('pm-hide'); secEl.textContent = 'Your results';
  var La = {}, Ra = S.module === 'A' ? T.readingA.answers : T.readingG.answers;
  T.listening.parts.forEach(function (p) { for (var k in p.answers) La[k] = p.answers[k]; });
  function mark(store, key) { var c = 0, rows = ''; for (var n = 1; n <= 40; n++) { var ok = isRight(store[n], key[n]); if (ok) c++; rows += '<tr><td>' + n + '</td><td>' + esc(store[n] || '\u2014') + '</td><td>' + esc([].concat(key[n])[0]) + '</td><td class="' + (ok ? 'ok">\u2713' : 'no">\u2717') + '</td></tr>'; } return { c: c, rows: rows }; }
  var l = mark(S.ans.L, La), r = mark(S.ans.R, Ra);
  var Lb = bandFrom(l.c, L_TAB), Rb = bandFrom(r.c, S.module === 'A' ? RA_TAB : RG_TAB);
  S.results.L = S.done.L ? Lb : null; S.results.R = S.done.R ? Rb : null; S.results.Lc = l.c; S.results.Rc = r.c; save();
  screen('<div class="pm-res"><div class="pm-card" style="max-width:none"><h1>Your IELTS band scores</h1><p>' + esc(user.name) + ' \u00b7 ' + T.title + ' \u00b7 ' + (S.module === 'A' ? 'Academic' : 'General Training') + '</p>' +
    '<div class="pm-bands"><div class="pm-band"><b>' + (S.done.L ? Lb : '\u2014') + '</b><span>Listening<br>' + (S.done.L ? l.c + '/40' : 'Not taken') + '</span></div><div class="pm-band"><b>' + (S.done.R ? Rb : '\u2014') + '</b><span>Reading<br>' + (S.done.R ? r.c + '/40' : 'Not taken') + '</span></div><div class="pm-band"><b id="bw">' + (S.done.W ? '\u2026' : '\u2014') + '</b><span>Writing<br>' + (S.done.W ? 'AI estimate' : 'Not taken') + '</span></div><div class="pm-band"><b id="bs">' + (S.done.S ? '\u2026' : '\u2014') + '</b><span>Speaking<br>' + (S.done.S ? 'AI estimate' : 'Not taken') + '</span></div><div class="pm-band all"><b id="bo">\u2026</b><span>Overall band</span></div></div>' +
    '<p class="pm-note">Listening and Reading are marked against the answer key using the standard IELTS band tables. Writing and Speaking are estimated by AI against the official IELTS band descriptors, and a PrepEve trainer will check them.</p>' +
    '<div class="pm-row"><a class="pm-btn green" id="wa" target="_blank" rel="noopener">Send my test to a trainer on WhatsApp</a><button class="pm-btn ghost" id="again">Back to test menu</button></div></div>' +
    '<div id="wfb"></div><div id="sfb"></div>' +
    (S.done.L ? '<details class="pm-fb"><summary><b>Listening answers</b> (' + l.c + '/40)</summary><table class="pm-tbl"><tr><th>#</th><th>Your answer</th><th>Correct</th><th></th></tr>' + l.rows + '</table></details>' : '') +
    (S.done.R ? '<details class="pm-fb"><summary><b>Reading answers</b> (' + r.c + '/40)</summary><table class="pm-tbl"><tr><th>#</th><th>Your answer</th><th>Correct</th><th></th></tr>' + r.rows + '</table></details>' : '') + '</div>');
  $('#again').onclick = home;
  var W = S.module === 'A' ? T.writing.academic : T.writing.gt;
  function crit(o) { return '<div class="pm-crit">' + Object.keys(o.criteria).map(function (k) { return '<span>' + esc(k) + '</span><b>' + o.criteria[k] + '</b>'; }).join('') + '</div><ul>' + (o.feedback || []).map(function (f) { return '<li>' + esc(f) + '</li>'; }).join('') + '</ul>'; }
  var wP = S.done.W && (S.writing.t1 || S.writing.t2) ? Promise.all([aiScore('writing_task1', W.t1.prompt, S.writing.t1 || ''), aiScore('writing_task2', W.t2.prompt, S.writing.t2 || '')]).then(function (a) {
    var wb = Math.floor(((a[0].band + 2 * a[1].band) / 3) * 2) / 2; S.results.W = wb; save();
    $('#bw').textContent = wb;
    $('#wfb').innerHTML = '<div class="pm-fb"><h3>Writing Task 1: band ' + a[0].band + '</h3>' + crit(a[0]) + '</div><div class="pm-fb"><h3>Writing Task 2: band ' + a[1].band + '</h3>' + crit(a[1]) + '</div>';
  }) : Promise.reject();
  var sTx = S.speak.map(function (x) { return x.part + ' \u2013 Q: ' + x.q + '\nA: ' + (x.a || '(no transcript)') + (x.m ? '\n[speaking time ' + x.m.speak + 's, pauses over 1.5s: ' + x.m.pauses + ', longest pause ' + x.m.longest + 's]' : ''); }).join('\n\n');
  var fl = fluency();
  var sP = S.done.S && S.speak.some(function (x) { return x.a; }) ? aiScore('speaking', 'IELTS Speaking test, parts 1 to 3', sTx, fl.txt).then(function (a) {
    S.results.S = a.band; save(); $('#bs').textContent = a.band;
    $('#sfb').innerHTML = '<div class="pm-fb"><h3>Speaking: band ' + a.band + '</h3>' + crit(a) + fl.html + '<p class="pm-note">Pronunciation is estimated from the transcript only. Your trainer will confirm it from your recording.</p></div>';
  }) : Promise.reject();
  Promise.allSettled([wP, sP]).then(function () {
    if (S.done.W && S.results.W == null) $('#bw').textContent = 'Trainer';
    if (S.done.S && S.results.S == null) $('#bs').textContent = 'Trainer';
    var b = [S.results.L, S.results.R, S.results.W, S.results.S].filter(function (x) { return x != null; });
    $('#bo').textContent = b.length === 4 ? roundOverall((b[0] + b[1] + b[2] + b[3]) / 4) : (Object.keys(S.done).length < 4 ? 'Full test only' : 'After marking');
    var sum = 'Mock ' + T.id + ' (' + (S.module === 'A' ? 'Academic' : 'GT') + '): L ' + (S.results.L != null ? S.results.L : '-') + ' R ' + (S.results.R != null ? S.results.R : '-') + ' W ' + (S.results.W != null ? S.results.W : '-') + ' S ' + (S.results.S != null ? S.results.S : '-') + ' Overall ' + $('#bo').textContent;
    if (!S.results.sent) { track('done', sum); S.results.sent = 1; save(); }
    var msg = 'Hi PrepEve! I ' + (Object.keys(S.done).length < 4 ? 'practised part of ' : 'finished ') + T.title + '.\n' + sum + (S.done.W ? '\n\nWriting Task 1:\n' + (S.writing.t1 || '').slice(0, 1500) + '\n\nWriting Task 2:\n' + (S.writing.t2 || '').slice(0, 2500) : '');
    $('#wa').href = WA + encodeURIComponent(msg);
  });
}

/* ---------- lead tracking ---------- */
function track(stage, sum) {
  if (!user.phone) return;
  var band = stage === 'start' ? 'Started mock ' + T.id + ' (' + (S.module === 'A' ? 'Academic' : 'GT') + ')' : sum;
  var url = SHEET + '?name=' + encodeURIComponent(user.name) + '&phone=' + encodeURIComponent(user.phone) + '&band=' + encodeURIComponent(band) + '&source=' + encodeURIComponent('mock-test-' + T.id) + '&t=' + Date.now();
  try { fetch(url, { method: 'GET', mode: 'no-cors', keepalive: true }).catch(function () {}); } catch (e) {}
  if (typeof window.gtag === 'function') window.gtag('event', stage === 'start' ? 'mock_test_start' : 'mock_test_complete', { test_id: T.id });
}

window.addEventListener('beforeunload', function (e) { if (S.sec && !S.done[S.sec]) { e.preventDefault(); e.returnValue = ''; } });
if (S.sec === 'R' && !S.done.R) reading(); else if (S.sec === 'W' && !S.done.W) writing(); else home();
})();
