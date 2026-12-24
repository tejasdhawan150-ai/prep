/* PrepEve French practice test engine (TEF Canada / TCF Canada style, estimated NCLC) */
(window.PE_GATE || Promise.resolve()).then(function () {
'use strict';
var PRIV = !!window.PE_PRIVATE, START = '/french-mock-test/start', NUM = String(window.PE_TEST.id).replace(/\D/g, '');
var T = window.PE_TEST, $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
var SHEET = 'https://script.google.com/macros/s/AKfycbxV6D1QlPWjlPg7QNH4RBQb3PoyisOElpEaKW_mbFkVkyeBfIJKPi7eiGfO42jUSTYLzg/exec';
var WA = 'https://wa.me/919877714284?text=';
var KEY = (PRIV ? 'pe_room_' : 'pe_mock_') + T.id;
/* Launch-time gate: name + WhatsApp number from the landing page. Skipped while the tests are private. */
var user = {}; try { user = JSON.parse(localStorage.getItem('pe_mock_user') || '{}'); } catch (e) {}
if (PRIV) user = { name: 'Tester', phone: '' };
if (!user || typeof user !== 'object') user = {};
/* browsers that block storage come from the sign-up page with ?go=1 */
if (!user.name && /[?&]go=1/.test(location.search)) user = { name: 'Guest', phone: '' };
if (!user.name) { location.replace(START + '?need=1&t=' + NUM); return; }

var NAME = { CO: 'Listening', CE: 'Reading', EE: 'Writing', EO: 'Speaking' };
var FRN = { CO: 'Compréhension orale', CE: 'Compréhension écrite', EE: 'Expression écrite', EO: 'Expression orale' };
var SK = ['CO', 'CE', 'EE', 'EO'];
function blank() { return { sec: '', ans: { CO: {}, CE: {} }, writing: { t1: '', t2: '' }, speak: [], done: {}, left: {}, coAt: 0, results: {}, pos: {}, started: 0 }; }
var S = blank();
try { var saved = JSON.parse(localStorage.getItem(KEY) || 'null'); if (saved && saved.ans && saved.ans.CO && saved.ans.CE) { for (var f in S) if (saved[f] == null) saved[f] = S[f]; S = saved; } } catch (e) {}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

var main = $('#pm-main'), nav = $('#pm-nav'), timerEl = $('#pm-timer'), secEl = $('#pm-sec');
$('#pm-cand').textContent = 'Candidate: ' + user.name;
function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
/* a stand-alone « ? » or « : » is not a word, as in the real exams */
var LET = /[0-9a-z\u00c0-\u024f]/i;
function wc(t) { return (String(t || '').match(/\S+/g) || []).filter(function (w) { return LET.test(w); }).length; }
/* French spacing: the space before ? ! : ; », after « and in « 9 h » or « 80 $ » must not break across two lines */
function nb(t) { return String(t).replace(/(<[^>]*>)|[ \u202f]+(?=[?!:;\u00bb])|(\u00ab)[ \u202f]*|(\d) (?=h\b|[$%\u20ac])/g, function (m, tag, q, d) { return tag || (q || d || '') + '\u00a0'; }).replace(/\u00a0{2,}/g, '\u00a0').replace(/([a-z\u00c0-\u024f])'(?=[a-z\u00c0-\u024f])/gi, '$1\u2019'); }
(function fix(o) { Object.keys(o).forEach(function (k) { if (typeof o[k] === 'string') o[k] = nb(o[k]); else if (o[k] && typeof o[k] === 'object') fix(o[k]); }); })(T);
function mmss(s) { s = Math.max(0, Math.round(s)); return Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); }

/* objective items, each with its recording / document index and question type */
var CO_ITEMS = [], CE_ITEMS = [];
T.co.clips.forEach(function (c, i) { c.items.forEach(function (it) { it.at = i; it.type = c.type; CO_ITEMS.push(it); }); });
T.ce.docs.forEach(function (d, i) { d.items.forEach(function (it) { it.at = i; it.type = d.type; CE_ITEMS.push(it); }); });

/* ---------- timer ---------- */
var tick = null;
function startTimer(sec, secs, onEnd) {
  clearInterval(tick);
  if (S.left[sec] == null) S.left[sec] = secs;
  function draw() { var s = Math.max(0, S.left[sec]); timerEl.textContent = mmss(s); timerEl.classList.toggle('low', s <= 300); }
  draw();
  tick = setInterval(function () { S.left[sec]--; draw(); if (S.left[sec] % 10 === 0) save(); if (S.left[sec] <= 0) { clearInterval(tick); onEnd(); } }, 1000);
}
function stopTimer() { clearInterval(tick); timerEl.textContent = ''; timerEl.classList.remove('low'); }

/* ---------- estimated NCLC ----------
   15 questions per skill, 5 each at A2, B1 and B2. The raw score sets the level, which is then held down
   unless enough questions at the matching level are right: NCLC 5 needs 3 of the 5 B1 questions and
   NCLC 7 needs 3 of the 5 B2 questions. There are no C1 questions, so Listening and Reading stop at NCLC 8+. */
var RAW = [[14, 8], [12, 8], [10, 7], [8, 6], [6, 5], [4, 4]];
function cefr(n) { return n <= 3 ? 'A1' : n === 4 ? 'A2' : n <= 6 ? 'B1' : n <= 8 ? 'B2' : n <= 10 ? 'C1' : 'C2'; }
/* IRCC equivalence charts (TEF Canada: Équivalence ancien score; TCF Canada: test scores). Order: CO, CE, EE, EO. */
var EQ = {
  10: { tef: ['316\u2013360', '263\u2013300', '393\u2013450', '393\u2013450'], tcf: ['549\u2013699', '549\u2013699', '16\u201320', '16\u201320'] },
  9: { tef: ['298\u2013315', '248\u2013262', '371\u2013392', '371\u2013392'], tcf: ['523\u2013548', '524\u2013548', '14\u201315', '14\u201315'] },
  8: { tef: ['280\u2013297', '233\u2013247', '349\u2013370', '349\u2013370'], tcf: ['503\u2013522', '499\u2013523', '12\u201313', '12\u201313'] },
  7: { tef: ['249\u2013279', '207\u2013232', '310\u2013348', '310\u2013348'], tcf: ['458\u2013502', '453\u2013498', '10\u201311', '10\u201311'] },
  6: { tef: ['217\u2013248', '181\u2013206', '271\u2013309', '271\u2013309'], tcf: ['398\u2013457', '406\u2013452', '7\u20139', '7\u20139'] },
  5: { tef: ['181\u2013216', '151\u2013180', '226\u2013270', '226\u2013270'], tcf: ['369\u2013397', '375\u2013405', '6', '6'] },
  4: { tef: ['145\u2013180', '121\u2013150', '181\u2013225', '181\u2013225'], tcf: ['331\u2013368', '342\u2013374', '4\u20135', '4\u20135'] }
};
function eq(n, k, exam) { var i = SK.indexOf(k); if (n == null) return '\u2014'; if (n > 10) n = 10; if (n <= 3) return 'below ' + EQ[4][exam][i].split('\u2013')[0]; return EQ[n][exam][i]; }
function mark(items, store) {
  var c = 0, lv = { A2: [0, 0], B1: [0, 0], B2: [0, 0] }, ty = {}, tyo = [];
  items.forEach(function (it) {
    var ok = store[it.n] === it.a; if (ok) c++;
    lv[it.lvl][1]++; if (ok) lv[it.lvl][0]++;
    if (!ty[it.type]) { ty[it.type] = [0, 0]; tyo.push(it.type); } ty[it.type][1]++; if (ok) ty[it.type][0]++;
  });
  var n = 3; for (var i = 0; i < RAW.length; i++) if (c >= RAW[i][0]) { n = RAW[i][1]; break; }
  var cap = '';
  if (lv.A2[0] < 3 && n > 3) { n = 3; cap = 'Held at NCLC 3 or below: fewer than 3 of the 5 A2 questions were right.'; }
  else if (lv.B1[0] < 3 && n > 4) { n = 4; cap = 'Held at NCLC 4: NCLC 5 needs at least 3 of the 5 B1 questions right.'; }
  else if (lv.B2[0] < 3 && n > 6) { n = 6; cap = 'Held at NCLC 6: NCLC 7 needs at least 3 of the 5 B2 questions right.'; }
  return { c: c, n: n, plus: c >= 14 && !cap, lv: lv, ty: ty, tyo: tyo, cap: cap };
}
function nclcTxt(n, plus) { return n == null ? '\u2014' : n <= 3 ? '\u22643' : n + (plus ? '+' : ''); }

/* ---------- questions ---------- */
function mcq(it, store) {
  var h = '<div class="pm-q" id="q' + it.n + '"><p class="pm-qt"><span class="qn">' + it.n + '</span><span lang="fr">' + esc(it.q) + '</span></p><div class="opts" lang="fr" role="radiogroup" aria-label="Question ' + it.n + '">';
  it.o.forEach(function (o, i) { var L = 'ABCD'[i]; h += '<label><input type="radio" name="q' + it.n + '" data-q="' + it.n + '" value="' + L + '"' + (store[it.n] === L ? ' checked' : '') + '> <b>' + L + '</b><span>' + esc(o) + '</span></label>'; });
  return h + '</div></div>';
}
/* bind to the screen's own wrapper, never to the permanent <main>, so one section can never write into another */
function bindInputs(root, store, items) {
  root.addEventListener('change', function (e) { var q = e.target.getAttribute('data-q'); if (!q) return; store[q] = e.target.value; save(); drawNav(items, store); });
}
var navGo = null;
/* the buttons are built once per section and then only recoloured, so a tap is never lost and the bar stays where it is */
function drawNav(items, store) {
  if (nav.getAttribute('data-sec') !== S.sec) {
    nav.setAttribute('data-sec', S.sec);
    nav.innerHTML = '<div class="pm-nums">' + items.map(function (it) { return '<button type="button" data-go="' + it.n + '">' + it.n + '</button>'; }).join('') + '</div>';
  }
  $$('[data-go]', nav).forEach(function (b, i) { var n = items[i].n, on = !!store[n]; b.classList.toggle('ans', on); b.setAttribute('aria-label', 'Question ' + n + (on ? ', answered' : '')); });
  nav.classList.remove('pm-hide');
}
/* mark the questions of the open recording or document and bring them into view; Listening locks the others */
function navAt(items, at, lock) {
  var first = null;
  $$('[data-go]', nav).forEach(function (b, i) { var on = items[i].at === at; if (on && !first) first = b; b.classList.toggle('now', on); b.disabled = !!lock && !on; });
  if (first) first.parentNode.scrollLeft = first.offsetLeft - first.parentNode.offsetLeft - 8;
}
nav.addEventListener('click', function (e) {
  var n = e.target.getAttribute('data-go'); if (!n) return;
  if (navGo) navGo(+n);
  var el = document.getElementById('q' + n); if (el && el.offsetParent) { el.scrollIntoView({ block: 'center', behavior: 'smooth' }); var i = el.querySelector('input'); if (i) setTimeout(function () { i.focus({ preventScroll: true }); }, 300); }
});

/* ---------- audio: recorded file when present, French browser speech as the fallback ---------- */
var synth = window.speechSynthesis, voices = [], onVoices = null;
function loadVoices() { try { voices = synth ? synth.getVoices() : []; } catch (e) { voices = []; } }
function newVoices() { loadVoices(); if (onVoices) onVoices(); }
if (synth) { loadVoices(); try { synth.addEventListener('voiceschanged', newVoices); } catch (e) { synth.onvoiceschanged = newVoices; } }
function frVoices(acc) {
  var fr = voices.filter(function (v) { return /^fr([-_]|$)/i.test(v.lang); });
  if (acc) { var a = fr.filter(function (v) { return new RegExp('^fr[-_]' + acc, 'i').test(v.lang); }); if (a.length) return a; }
  var ff = fr.filter(function (v) { return /^fr[-_](FR|CA)/i.test(v.lang); });
  return ff.length ? ff : fr;
}
var FEM = /denise|sylvie|julie|nathalie|virginie|juliette|l[ée]a\b|hortense|caroline|am[ée]lie|audrey|aur[ée]lie|marie|[ée]lo[iï]se|c[ée]line|vivienne|brigitte|coralie|chantal|female|femme|google fran/i;
var MAL = /henri|antoine|\bjean\b|\bpaul\b|claude|thomas|nicolas|daniel|jacques|r[ée]my|alain|guillaume|thierry|fabrice|\bmale\b|homme/i;
function pickVoice(g, acc) {
  var near = frVoices(acc), all = frVoices(); if (!all.length) return null;
  function is(v) { return g === 'M' ? MAL.test(v.name) && !/female|femme/i.test(v.name) : FEM.test(v.name); }
  return near.filter(is)[0] || all.filter(is)[0] || near[g === 'M' ? Math.min(1, near.length - 1) : 0];
}
var stopAudio = false, runId = 0, mute = 0; /* mute: tries in a row that made no sound; 2 = this device cannot read French aloud */
function killAudio() { runId++; stopAudio = true; if (synth) try { synth.cancel(); } catch (e) {} try { player.pause(); } catch (e) {} }
/* short pieces: some Chrome voices stop after about 15 seconds of one long sentence */
function pieces(text) {
  var out = [];
  (String(text).replace(/\s+/g, ' ').replace(/\u2019/g, "'").match(/[^.!?\u2026]+[.!?\u2026]*/g) || []).forEach(function (s) {
    while (s.length > 150) { var k = 140; while (k > 40 && !/[,;:]/.test(s[k])) k--; if (k <= 40) break; out.push(s.slice(0, k + 1)); s = s.slice(k + 1); }
    out.push(s);
  });
  return out.map(function (s) { return s.trim(); }).filter(function (s) { return LET.test(s); });
}
function say(text, g, acc) {
  return new Promise(function (res) {
    var parts = pieces(text), i = 0, me = runId;
    (function next() {
      if (!synth || stopAudio || me !== runId || mute > 1 || i >= parts.length) return res();
      var t = parts[i++], u = new SpeechSynthesisUtterance(t), vo = pickVoice(g, acc), on = false, fired = false, more = 0, guard;
      if (vo) u.voice = vo; u.lang = vo ? vo.lang.replace('_', '-') : (acc === 'CA' ? 'fr-CA' : 'fr-FR'); u.rate = 0.92; u.pitch = g === 'M' ? 0.85 : 1.05;
      function go() {
        if (fired) return; fired = true; clearTimeout(guard);
        if (on) mute = 0; else if (++mute === 1) i--; /* no sound at all: try the same line once more */
        next();
      }
      /* never hang: move on when the voice does not start, or when it never says that it has finished */
      function late() { if (fired) return; if (on && synth.speaking && more++ < 4) { guard = setTimeout(late, 3000); return; } u.onend = u.onerror = null; try { synth.cancel(); } catch (e) {} setTimeout(go, 100); }
      guard = setTimeout(late, 6000);
      u.onstart = function () { on = true; clearTimeout(guard); guard = setTimeout(late, 3000 + t.length * 130); };
      u.onend = function () { on = true; go(); }; u.onerror = go;
      try { synth.speak(u); } catch (e) { go(); }
    })();
  });
}
var player = new Audio(); player.preload = 'auto';
function unlockAudio() {
  if (T.audio) try { player.src = '/assets/mock/audio/silence.mp3'; var p = player.play(); if (p) p.catch(function () {}); } catch (e) {}
  if (synth) try { var u = new SpeechSynthesisUtterance(' '); u.volume = 0; synth.speak(u); } catch (e) {}
}
function playFile(name, fallback) {
  return new Promise(function (res) {
    if (stopAudio) return res();
    var done = false, slow = setTimeout(fb, 10000);
    function off() { done = true; clearTimeout(slow); player.onended = player.onerror = player.onplaying = null; }
    function end() { if (done) return; off(); res(); }
    function fb() { if (done) return; off(); try { player.pause(); } catch (e) {} fallback().then(res); }
    player.onended = end; player.onerror = fb; player.onplaying = function () { clearTimeout(slow); };
    player.src = (/^(check|co-intro|eo-end)$/.test(name) ? T.audio.replace(/t\d+\/$/, '') : T.audio) + name + '.mp3';   /* these three are shared by all tests */
    var p = player.play(); if (p) p.catch(fb);
  });
}
function speak(name, text, g, acc) { var tts = function () { return say(text, g, acc); }; return T.audio ? playFile(name, tts) : tts(); }
function playClip(c, i) {
  var me = runId, tts = function () {
    return c.script.reduce(function (p, l) { return p.then(function () { return stopAudio || me !== runId || mute > 1 ? null : say(l[2], l[0], c.acc).then(function () { return wait(350); }); }); },
      say('Document ' + (i + 1) + '.', 'F', 'FR').then(function () { return wait(500); }));
  };
  return T.audio ? playFile(c.id, tts) : tts();
}
function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
function hasFrench() { loadVoices(); return frVoices().length > 0; }

/* ---------- screens: each one renders into a fresh wrapper ---------- */
function screen(html) { main.innerHTML = '<div id="pm-scr">' + html + '</div>'; window.scrollTo(0, 0); return $('#pm-scr'); }
var CMP = '<div class="pm-tw"><table class="pm-tbl pm-cmp"><caption>This practice test is shorter than the real exams</caption><tr><th>Section</th><th>This practice test</th><th>Real TEF Canada</th><th>Real TCF Canada</th></tr>' +
  '<tr><td>Listening</td><td>15 questions, about 12 min</td><td>40 questions, 40 min</td><td>39 questions, 35 min</td></tr>' +
  '<tr><td>Reading</td><td>15 questions, 25 min</td><td>40 questions, 60 min</td><td>39 questions, 60 min</td></tr>' +
  '<tr><td>Writing</td><td>2 tasks, 45 min</td><td>2 tasks, 60 min</td><td>3 tasks, 60 min</td></tr>' +
  '<tr><td>Speaking</td><td>2 tasks, about 10 min, no live examiner</td><td>2 tasks with an examiner, 15 min</td><td>3 tasks with an examiner, 12 min</td></tr></table></div>' +
  '<p class="pm-note">Real-exam figures are the formats published by the test organisers. Check the official TEF Canada and TCF Canada pages before you book, as formats can change.</p>';

var UP = 'Time is up. Your answers for this section are submitted.';
function leave() { home('Your answers are saved. The clock stops until you come back to this section.'); }
function home(msg) {
  killAudio(); stopTimer(); nav.classList.add('pm-hide'); navGo = onVoices = null; secEl.textContent = 'French practice'; S.sec = ''; save();
  msg = typeof msg === 'string' ? msg : '';
  var secs = [['CO', '15 questions \u00b7 about 12 min \u00b7 each recording plays once'], ['CE', '15 questions \u00b7 25 min'], ['EE', '2 tasks \u00b7 45 min'], ['EO', '2 tasks \u00b7 about 10 min \u00b7 microphone']];
  var next = secs.filter(function (s) { return !S.done[s[0]]; })[0], any = Object.keys(S.done).length;
  var scr = screen('<div class="pm-card">' + (msg ? '<p class="pm-warn" role="status">' + msg + '</p>' : '') + '<h1>' + esc(T.title) + '</h1>' +
    '<p>A shorter practice test for <b>TEF Canada</b> and <b>TCF Canada</b>: listening, reading, writing and speaking, with French content and English instructions. Difficulty rises from A2 to B2, and you get an <b>estimated NCLC level</b> for each skill. It is not an official TEF or TCF score, and it is not a full-length exam.</p>' +
    CMP +
    '<div class="pm-choice">' + secs.map(function (s) { var k = s[0], d = S.done[k], mid = !d && (k === 'CO' ? S.coAt > 0 : S.left[k] != null); return '<div class="pm-srow"><span class="pm-srow-i" aria-hidden="true">' + (d ? '\u2705' : '\u25cb') + '</span><span class="pm-srow-t"><b>' + NAME[k] + '</b> <span lang="fr" class="pm-note">' + FRN[k] + '</span><br><span class="pm-note">' + s[1] + '</span></span><button type="button" class="pm-btn ' + (d ? 'ghost' : '') + ' pm-sm" data-sec="' + k + '">' + (d ? 'Redo' : mid ? 'Continue' : 'Practise') + '</button></div>'; }).join('') + '</div>' +
    '<div class="pm-row">' + (next ? '<button type="button" class="pm-btn" id="go">' + (any ? 'Continue full test: ' : 'Start full test: ') + NAME[next[0]] + '</button>' : '') +
    (any ? '<button type="button" class="pm-btn ' + (next ? 'ghost' : '') + '" id="res">See my NCLC estimate</button><button type="button" class="pm-btn ghost" id="reset">Start again</button>' : '') + '</div>' +
    '<details class="pm-fb"><summary><b>Which tasks match TEF Canada, and which match TCF Canada?</b></summary><ul>' +
    '<li><b>Listening and Reading:</b> multiple-choice questions on recordings and texts that get harder as you go, as in both exams.</li>' +
    '<li><b>Writing Task 1:</b> ' + esc(T.ee.t1.matches) + '</li><li><b>Writing Task 2:</b> ' + esc(T.ee.t2.matches) + '</li>' +
    '<li><b>Speaking Task 1:</b> ' + esc(T.eo.t1.matches) + '</li><li><b>Speaking Task 2:</b> ' + esc(T.eo.t2.matches) + '</li>' +
    '<li>TCF Canada also has a guided interview (Speaking Task 1) and a second writing task (Writing Task 2). Neither is in this practice test.</li></ul></details>' +
    '<p class="pm-note" style="margin-top:14px">Listening uses your speakers and Speaking uses your microphone. Use Google Chrome on a laptop or Android phone for French audio and live transcription. All texts, recordings, people and places in this test are fictional and written for practice.</p></div>');
  var run = { CO: listening, CE: reading, EE: writing, EO: speaking };
  function redo(k) {
    gen++; delete S.done[k]; delete S.results[k]; delete S.left[k]; delete S.pos[k];
    if (k === 'CO') { S.ans.CO = {}; S.coAt = 0; S.coText = 0; }
    if (k === 'CE') S.ans.CE = {};
    if (k === 'EE') S.writing = { t1: '', t2: '' };
    if (k === 'EO') { S.speak = []; REC = []; }
    save();
  }
  $$('[data-sec]', scr).forEach(function (b) { b.onclick = function () {
    var k = b.getAttribute('data-sec');
    if (S.done[k]) { if (!confirm('Redo this section? Your earlier answers for it will be cleared.')) return; redo(k); }
    run[k]();
  }; });
  var go = $('#go'), rs = $('#reset'), re = $('#res');
  if (go) go.onclick = function () { run[next[0]](); };
  if (rs) rs.onclick = function () { if (confirm('Delete your answers and start again?')) { try { localStorage.removeItem(KEY); } catch (e) {} gen++; S = blank(); REC = []; home(); } };
  if (re) re.onclick = results;
}
function started() { if (!S.started) { S.started = 1; save(); track('start'); } }

/* ---------- Listening (Compréhension orale) ---------- */
var NOFR = 'Play the sample. If you do not hear clear French, open this test in Google Chrome on a laptop, or add French in your phone\u2019s text-to-speech settings. You can also do Reading, Writing and Speaking first.';
function listening() {
  S.sec = 'CO'; save(); secEl.textContent = 'Listening'; nav.classList.add('pm-hide'); navGo = null; started();
  if (!synth && !T.audio) { screen('<div class="pm-card"><h2>Audio is not supported in this browser</h2><p>Please open this test in Google Chrome to take the Listening section. You can take the other sections here.</p><div class="pm-row"><button type="button" class="pm-btn ghost" id="back">Back to test menu</button></div></div>'); $('#back').onclick = home; return; }
  var clips = T.co.clips;
  var chk = screen('<div class="pm-card"><h2>Listening: check your sound first</h2><p>There are 10 recordings and 15 questions, from short messages to a radio interview. As in the real exams, <b>each recording plays once</b> and you cannot go back. You get a few seconds to read the questions before each recording and a few seconds to answer after it.</p>' +
    (S.coAt ? '<p><b>You stopped at recording ' + (S.coAt + 1) + '.</b> The test continues from there, and your earlier answers are kept.</p>' : '') +
    '<p>Put on headphones if you have them, play the sample and set the volume.</p><p class="pm-warn pm-hide" id="vwarn" role="status"></p><div class="pm-row"><button type="button" class="pm-btn ghost" id="csam">Play a sample</button><button type="button" class="pm-btn" id="cgo">Start the recordings</button><button type="button" class="pm-btn ghost" id="back">Back to test menu</button></div></div>');
  function warn(t) { var w = $('#vwarn', chk); w.innerHTML = t; w.classList.toggle('pm-hide', !t); }
  function check() { if (!T.audio) warn(hasFrench() ? '' : '<b>No French voice was found on this device,</b> so the recordings may be silent. ' + NOFR); }
  setTimeout(check, 700); onVoices = check;
  $('#back').onclick = home;
  $('#csam').onclick = function () {
    killAudio(); stopAudio = false; mute = 0; unlockAudio(); var me = runId;
    speak('check', 'Bonjour\u00a0! Si vous entendez bien cette phrase, vous pouvez commencer.', 'F', 'FR').then(function () { if (mute > 1 && me === runId) warn('<b>The sample did not play.</b> ' + NOFR); });
  };
  $('#cgo').onclick = function () {
    killAudio(); onVoices = null; unlockAudio(); stopAudio = false; mute = 0;
    var me = runId, asText = false; function dead() { return stopAudio || me !== runId; }
    var h = '<div class="pm-audio" id="aud" aria-live="polite"><span class="dot"></span><span id="audtx">Get ready. The first recording starts shortly.</span></div><div id="ask"></div>';
    clips.forEach(function (c, i) { h += '<div class="pm-part pm-hide" data-clip="' + i + '"><h3>' + esc(c.title) + ' <span class="pm-note">(' + c.items.length + ' question' + (c.items.length > 1 ? 's' : '') + ')</span></h3><p class="pm-note">' + esc(c.intro) + '</p>' + c.items.map(function (it) { return mcq(it, S.ans.CO); }).join('') + '</div>'; });
    var scr = screen(h + '<button type="button" class="pm-link" id="cout">Stop and go to the menu</button>'); bindInputs(scr, S.ans.CO, CO_ITEMS); drawNav(CO_ITEMS, S.ans.CO); navAt(CO_ITEMS, -1, true);
    timerEl.textContent = 'Audio';
    $('#cout', scr).onclick = function () { if (confirm('Stop Listening? Your answers are kept, and you can continue later from recording ' + (S.coAt + 1) + '.')) home('Listening is stopped. Your answers are saved, and you can continue from recording ' + (S.coAt + 1) + '.'); };
    function show(i) { $$('[data-clip]', scr).forEach(function (el, k) { el.classList.toggle('pm-hide', k !== i); }); navAt(CO_ITEMS, i, true); window.scrollTo(0, 0); }
    function status(t) { $('#audtx', scr).textContent = t; }
    function count(sec, label) {
      return new Promise(function (r) {
        var left = sec;
        (function step() { if (dead()) return r(); status(label + ' (' + left + ' s)'); if (left-- <= 0) return r(); setTimeout(step, 1000); })();
      });
    }
    /* the voice made no sound: let the student choose, so that no recording is lost in silence */
    function noSound(c) {
      status(c.title + ': the French voice did not start');
      $('#ask', scr).innerHTML = '<div class="pm-warn" role="alert"><p>This device could not play the recording. Turn the sound on and try again, or read the text of the recordings instead.</p><div class="pm-row"><button type="button" class="pm-btn pm-sm" id="sagain">Try again</button><button type="button" class="pm-btn ghost pm-sm" id="stext">Read the text instead</button></div></div>';
      return new Promise(function (r) { function end(v) { return function () { $('#ask', scr).innerHTML = ''; r(v); }; } $('#sagain', scr).onclick = end(false); $('#stext', scr).onclick = end(true); });
    }
    (async function () {
      await wait(700); if (dead()) return;
      if (!S.coAt) await speak('co-intro', T.co.intro, 'F', 'FR');
      for (var i = S.coAt; i < clips.length; i++) {
        if (dead()) return;
        var c = clips[i], many = c.items.length > 1 ? 's' : ''; show(i);
        if (mute < 2) await count(c.read || 10, c.title + ': read the question' + many);
        if (dead()) return;
        if (!asText) {
          status(c.title + ': listen (played once)');
          await playClip(c, i); if (dead()) return;
          if (mute > 1) { asText = await noSound(c); if (dead()) return; if (!asText) { mute = 0; unlockAudio(); i--; continue; } S.coText = 1; save(); }
        }
        if (asText) {
          var words = wc(c.script.map(function (l) { return l[2]; }).join(' '));
          $('#ask', scr).innerHTML = '<div class="pm-trs" lang="fr">' + lines(c) + '</div>';
          await count(Math.max(20, Math.round(words / 2)), c.title + ': read the text');
          if (dead()) return; $('#ask', scr).innerHTML = '';
        }
        await count(c.answer || 10, c.title + ': choose your answer' + many);
        if (dead()) return;
        S.coAt = i + 1; save();
      }
      finishCO();
    })();
  };
}
function lines(c) { return c.script.map(function (l) { return '<p><b>' + esc(l[1]) + '\u00a0:</b> ' + esc(l[2]) + '</p>'; }).join(''); }
function finishCO() { S.done.CO = 1; S.coAt = 0; home('Listening is finished. Your answers are submitted.'); }

/* ---------- Reading (Compréhension écrite) ---------- */
function reading() {
  S.sec = 'CE'; save(); secEl.textContent = 'Reading'; started();
  var docs = T.ce.docs, cur = 0, OUT = '<button type="button" class="pm-link" data-out="1">Save and go to the menu</button>';
  var h = '<div class="pm-tabs" aria-label="Documents">' + docs.map(function (d, i) { return '<button type="button" data-d="' + i + '">Doc ' + (i + 1) + '</button>'; }).join('') + '</div>';
  docs.forEach(function (d, i) {
    var a = d.items[0].n, b = d.items[d.items.length - 1].n;
    h += '<div class="pm-part pm-split" data-doc="' + i + '"><div><div class="pm-pass" lang="fr"><p class="pm-dt">' + esc(d.title) + '</p>' + d.html + '</div></div><div><p class="pm-ins">Question' + (a === b ? ' ' + a : 's ' + a + '\u2013' + b) + '. Choose the correct answer.</p>' + d.items.map(function (it) { return mcq(it, S.ans.CE); }).join('') +
      '<div class="pm-row">' + (i > 0 ? '<button type="button" class="pm-btn ghost" data-mv="-1">Previous</button>' : '') + (i < docs.length - 1 ? '<button type="button" class="pm-btn" data-mv="1">Next document</button>' : '<button type="button" class="pm-btn green" id="cfin">Submit Reading</button>') + OUT + '</div></div></div>';
  });
  var scr = screen(h);
  function show(i) { cur = S.pos.CE = i; navAt(CE_ITEMS, i); $$('[data-doc]', scr).forEach(function (el, k) { el.classList.toggle('pm-hide', k !== i); }); $$('[data-d]', scr).forEach(function (b, k) { b.classList.toggle('on', k === i); b.setAttribute('aria-pressed', k === i ? 'true' : 'false'); }); }
  bindInputs(scr, S.ans.CE, CE_ITEMS); drawNav(CE_ITEMS, S.ans.CE); show(S.pos.CE || 0); save();
  navGo = function (n) { var it = CE_ITEMS.filter(function (x) { return x.n === n; })[0]; if (it && it.at !== cur) show(it.at); };
  scr.addEventListener('click', function (e) {
    var d = e.target.getAttribute('data-d'), mv = e.target.getAttribute('data-mv');
    if (e.target.getAttribute('data-out')) { leave(); return; }
    if (d != null) { show(+d); save(); top0(); }
    if (mv != null) { show(Math.max(0, Math.min(docs.length - 1, cur + (+mv)))); save(); top0(); }
    if (e.target.id === 'cfin') { var left = CE_ITEMS.filter(function (it) { return !S.ans.CE[it.n]; }).length; if (confirm((left ? left + ' question' + (left > 1 ? 's are' : ' is') + ' not answered. ' : '') + 'Submit your Reading answers? You cannot come back.')) finishCE(); }
  });
  function top0() { window.scrollTo(0, 0); $$('.pm-split > div', scr).forEach(function (x) { x.scrollTop = 0; }); }
  startTimer('CE', T.ce.time, function () { finishCE(UP); });
}
function finishCE(m) { S.done.CE = 1; delete S.pos.CE; home(m || 'Your Reading answers are submitted.'); }

/* ---------- Writing (Expression écrite) ---------- */
var ACC = ['é', 'è', 'ê', 'ë', 'à', 'â', 'ç', 'î', 'ï', 'ô', 'ù', 'û', 'œ', 'É', 'À', 'Ç', '\u00ab\u00a0', '\u00a0\u00bb', '\u2019'];
function kbd() { return '<div class="pm-kbd" role="group" aria-label="French characters">' + ACC.map(function (c) { return '<button type="button" data-c="' + esc(c) + '">' + esc(c.trim() || c) + '</button>'; }).join('') + '</div>'; }
function bindKbd(root, ta) {
  var k = $('.pm-kbd', root);
  k.onmousedown = function (e) { e.preventDefault(); }; /* the cursor and the phone keyboard stay where they are */
  k.onclick = function (e) { var c = e.target.getAttribute('data-c'); if (c == null) return; ta.focus(); ta.setRangeText(c, ta.selectionStart, ta.selectionEnd, 'end'); ta.oninput(); };
}
function writing() {
  S.sec = 'EE'; save(); secEl.textContent = 'Writing'; nav.classList.add('pm-hide'); navGo = null; started();
  var W = T.ee, cur = 't1';
  var scr = screen('<div class="pm-tabs"><button type="button" data-t="t1" class="on">Task 1</button><button type="button" data-t="t2">Task 2</button></div>' +
    '<div class="pm-wr"><div class="pm-pass" id="wp"></div><div>' + kbd() +
    '<textarea class="pm-ta" id="wta" lang="fr" spellcheck="false" autocomplete="off" autocorrect="off" autocapitalize="off" aria-label="Your answer"></textarea><div class="pm-wc" id="wwc" aria-live="polite"></div></div></div>' +
    '<p class="pm-note">Spell-check is off. You can move your own text with copy and paste, but you cannot paste text from outside. Spend about ' + W.t1.mins + ' minutes on Task 1 and ' + W.t2.mins + ' minutes on Task 2.</p><div class="pm-row"><button type="button" class="pm-btn green" id="wfin">Submit Writing</button><button type="button" class="pm-link" id="wout">Save and go to the menu</button></div>');
  var ta = $('#wta', scr);
  function show(t) {
    cur = S.pos.EE = t; $$('.pm-tabs button', scr).forEach(function (b) { var on = b.getAttribute('data-t') === t; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    $('#wp', scr).innerHTML = '<h3>Writing ' + W[t].label + '</h3><p class="pm-note">About ' + W[t].mins + ' minutes \u00b7 ' + W[t].min + ' to ' + W[t].max + ' words</p><div lang="fr">' + W[t].prompt + '</div><p class="pm-note">' + esc(W[t].matches) + '</p>';
    ta.value = S.writing[t]; upd();
  }
  function upd() { var n = wc(ta.value), w = W[cur]; $('#wwc', scr).textContent = 'Words: ' + n + (n < w.min ? '  (at least ' + w.min + ')' : n > w.max ? '  (more than ' + w.max + ': shorten it)' : '  \u2713 within ' + w.min + '\u2013' + w.max); }
  ta.oninput = function () { S.writing[cur] = ta.value; upd(); save(); };
  /* the student's own words can be moved; text from outside is blocked */
  var own = '';
  ta.oncopy = ta.oncut = function () { own = ta.value.slice(ta.selectionStart, ta.selectionEnd); };
  ta.onpaste = function (e) { var t = e.clipboardData ? e.clipboardData.getData('text') : ''; if (!own || t.replace(/\r/g, '') !== own) e.preventDefault(); };
  ta.ondrop = function (e) { e.preventDefault(); };
  bindKbd(scr, ta);
  $('.pm-tabs', scr).onclick = function (e) { var t = e.target.getAttribute('data-t'); if (t) { show(t); save(); } };
  $('#wfin', scr).onclick = function () {
    var no = ['t1', 't2'].filter(function (t) { return !S.writing[t].trim(); }).map(function (t) { return W[t].label; });
    if (confirm((no.length ? no.join(' and ') + (no.length > 1 ? ' are' : ' is') + ' empty. ' : '') + 'Submit your Writing? You cannot come back.')) finishW();
  };
  $('#wout', scr).onclick = leave;
  show(S.pos.EE || 't1'); startTimer('EE', W.time, function () { finishW(UP); });
}
function finishW(m) { S.done.EE = 1; delete S.pos.EE; home(m || 'Your Writing is submitted.'); }

/* ---------- Speaking (Expression orale) ---------- */
/* Recordings are kept in memory only (REC), on the student's device. They are lost when the page closes. */
var REC = [];
var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
var cut = null; /* ends the running recording when the student leaves Speaking */
function askMic() {
  var md = navigator.mediaDevices;
  return md && md.getUserMedia ? md.getUserMedia({ audio: true }).then(function (s) { s.getTracks().forEach(function (t) { t.stop(); }); return true; }, function () { return false; }) : Promise.resolve(false);
}
function record(maxSec, label) {
  return new Promise(function (res) {
    var box = $('#srec'), tx = '', past = '', rec = null, netErr = 0, mr = null, stream = null, chunks = [], left = maxSec, done = false, iv, typed = false, touched = false;
    var ac = null, meter = null, t0 = Date.now(), speakMs = 0, begun = false, silent = 0, pauses = 0, longest = 0, floor = null, lastVoice = 0;
    box.className = 'pm-rec'; box.innerHTML = '<span class="pm-dot" aria-hidden="true"></span><b>Recording: ' + esc(label) + '</b><span id="sleft"></span><button type="button" class="pm-btn ghost pm-sm" id="snext">I have finished</button><div class="pm-tr" id="stx" lang="fr"><span lang="en">(Your words will appear here as you speak.)</span></div>';
    /* no live transcription: the student types the answer, because the AI marks the text */
    function typeBox(why) {
      why += ' Type what you say in French: the AI marks this text.';
      if (typed) { $('#styn', box).textContent = why; return; }
      typed = true;
      $('#stx', box).outerHTML = '<div class="pm-tr"><p class="pm-note" id="styn" style="margin:0 0 6px">' + why + '</p>' + kbd() + '<textarea class="pm-ta pm-ta-s" id="sty" lang="fr" spellcheck="false" autocomplete="off" autocorrect="off" autocapitalize="off" aria-label="Type what you said">' + esc(tx) + '</textarea></div>';
      $('#sty', box).oninput = function () { touched = true; }; bindKbd(box, $('#sty', box));
    }
    function fin() {
      if (done) return; done = true; cut = null; timerEl.textContent = ''; clearInterval(iv); clearInterval(meter);
      try { rec && rec.stop(); } catch (e) {}
      try { ac && ac.close(); } catch (e) {}
      var ty = touched ? $('#sty', box).value : null;
      var m = ac ? { speak: Math.round(speakMs / 1000), span: Math.round(((lastVoice || Date.now()) - t0) / 1000), pauses: pauses, longest: Math.round(longest / 100) / 10 } : null;
      box.className = 'pm-rec off'; box.innerHTML = '<span class="pm-note">Saving your answer\u2026</span>';
      var got = new Promise(function (ok) {
        function out() { ok(chunks.length ? new Blob(chunks, { type: (mr && mr.mimeType) || chunks[0].type || 'audio/webm' }) : null); }
        if (!mr || mr.state === 'inactive') return out();
        mr.onstop = out; setTimeout(out, 1500); try { mr.stop(); } catch (e) { out(); }
      });
      Promise.all([got, wait(400)]).then(function (a) {
        if (stream) stream.getTracks().forEach(function (t) { t.stop(); });
        var text = String(ty == null ? tx : ty).trim();
        box.innerHTML = '<span class="pm-note">' + (a[0] ? 'Answer recorded.' : text ? 'Answer saved as text only.' : 'No answer was recorded.') + '</span>';
        res({ text: text, m: m, typed: ty != null && !!text, blob: a[0] });
      });
    }
    cut = fin; $('#snext', box).onclick = fin;
    $('#sleft', box).textContent = timerEl.textContent = mmss(left); if (box.scrollIntoView) box.scrollIntoView({ block: 'nearest' });
    iv = setInterval(function () { left--; $('#sleft', box).textContent = timerEl.textContent = mmss(left); if (left <= 0) fin(); }, 1000);
    var noMic = 'Your microphone is blocked or missing, so nothing is being recorded.';
    if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) navigator.mediaDevices.getUserMedia({ audio: true }).then(function (s) {
      if (done) { s.getTracks().forEach(function (t) { t.stop(); }); return; }
      stream = s;
      try { mr = new MediaRecorder(s); mr.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); }; mr.start(1000); } catch (e) { mr = null; }
      try {
        ac = new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume(); var an = ac.createAnalyser(); an.fftSize = 1024; ac.createMediaStreamSource(s).connect(an); var buf = new Float32Array(an.fftSize);
        meter = setInterval(function () {
          an.getFloatTimeDomainData(buf); var sum = 0; for (var i = 0; i < buf.length; i++) sum += buf[i] * buf[i]; var rms = Math.sqrt(sum / buf.length);
          if (floor === null || rms < floor) floor = rms; else floor += (rms - floor) * 0.004;
          if (rms > Math.max(0.012, floor * 3)) { speakMs += 100; if (begun && silent >= 1500) { pauses++; longest = Math.max(longest, silent); } silent = 0; begun = true; lastVoice = Date.now(); }
          else if (begun) silent += 100;
          /* some phones cannot record and transcribe at the same time */
          if (speakMs >= 10000 && !tx && !typed) typeBox('Your voice is being recorded, but your words are not turning into text on this device.');
        }, 100);
      } catch (e) { ac = null; }
    }).catch(function () { var r = rec; rec = null; try { r && r.abort(); } catch (e) {} if (!done) typeBox(noMic); });
    else { typeBox(noMic); return; }
    if (!Rec) { typeBox('Your voice is being recorded, but this browser cannot turn speech into text.'); return; }
    (function talk(lang) {
      var r = rec = new Rec(); r.lang = lang; r.continuous = true; r.interimResults = true;
      r.onresult = function (e) {
        var list = [], t, last;
        for (var i = 0; i < e.results.length; i++) {
          t = e.results[i][0].transcript.trim(); last = list.length - 1; if (!t) continue;
          /* Chrome on Android sends a growing sentence again and again: keep only the longest version */
          if (last >= 0 && t.toLowerCase().indexOf(list[last].toLowerCase()) === 0) list[last] = t; else list.push(t);
        }
        tx = (past + ' ' + list.join(' ')).trim(); if (done) return;
        if (typed) { if (!touched) $('#sty', box).value = tx; } else $('#stx', box).textContent = tx;
      };
      r.onerror = function (e) {
        var x = e.error || '';
        if (x === 'language-not-supported' && lang === 'fr-FR') { rec = null; if (!done) talk('fr-CA'); }
        else if (/not-allowed|language-not-supported|audio-capture/.test(x) || (x === 'network' && ++netErr > 2)) { rec = null; if (!done && !typed) typeBox('Your words are not turning into text in this browser.'); }
      };
      r.onend = function () { past = tx; if (!done && rec === r) setTimeout(function () { if (!done && rec === r) try { r.start(); } catch (e) {} }, 250); };
      try { r.start(); } catch (e) { rec = null; typeBox('Your words are not turning into text in this browser.'); }
    })('fr-FR');
  });
}
function prep(sec, label) {
  return new Promise(function (r) {
    var p = sec, box = $('#srec'), iv, el;
    box.className = 'pm-rec off'; box.innerHTML = '<b>' + esc(label) + ': <span id="prep">' + mmss(p) + '</span></b><button type="button" class="pm-btn ghost pm-sm" id="pskip">I am ready</button>';
    function end() { clearInterval(iv); if (box.isConnected) timerEl.textContent = ''; r(); }
    $('#pskip').onclick = end; el = $('#prep'); timerEl.textContent = mmss(p); /* also in the header, which is always visible on a phone */
    iv = setInterval(function () { p--; if (box.isConnected) el.textContent = timerEl.textContent = mmss(p); if (p <= 0 || !box.isConnected) end(); }, 1000);
  });
}
function speaking() {
  S.sec = 'EO'; secEl.textContent = 'Speaking'; nav.classList.add('pm-hide'); navGo = null; stopTimer(); started();
  var E = T.eo, half = S.speak.length > 0; S.speak = []; REC = []; save();
  var scr = screen('<div class="pm-card"><h2 id="sh">Speaking: before you start</h2>' + (half ? '<p class="pm-warn" role="status">You left Speaking before the end, so it starts again from Task 1.</p>' : '') + '<div id="sq"><p>Two tasks: a role-play where you ask for information, then giving and defending your opinion. Each task has 1 minute to prepare. Answer out loud, in French, as you would with the examiner. Allow microphone access when your browser asks.</p><p class="pm-note">Your recordings stay on this device. They are not uploaded, and they are lost when you close or reload this page. You can play them back, download them or share them from the results screen. Your browser turns your speech into text for the AI marking (Chrome uses Google\u2019s service).</p></div><p class="pm-warn pm-hide" id="mwarn" role="alert"></p><div id="scue"></div><div id="srec" class="pm-rec off"><span class="pm-note">Waiting to start\u2026</span></div><div class="pm-row" id="srow"><button type="button" class="pm-btn" id="sstart">Start Speaking</button><button type="button" class="pm-btn ghost pm-hide" id="snomic">Continue without a microphone</button><button type="button" class="pm-btn ghost" id="back">Back to test menu</button></div></div>');
  $('#back', scr).onclick = home;
  /* ask for the microphone before any clock runs */
  $('#sstart', scr).onclick = function () {
    var b = this; b.disabled = true; stopAudio = false; mute = 0; unlockAudio();
    $('#srec', scr).innerHTML = '<span class="pm-note">Allow the microphone if your browser asks\u2026</span>';
    askMic().then(function (ok) {
      if (!scr.isConnected) return; if (ok) return go();
      b.disabled = false; b.textContent = 'Try the microphone again'; $('#snomic', scr).classList.remove('pm-hide'); $('#srec', scr).innerHTML = '<span class="pm-note">Waiting to start\u2026</span>';
      var w = $('#mwarn', scr); w.classList.remove('pm-hide'); w.innerHTML = '<b>Your microphone is blocked or missing.</b> Allow it for this site in your browser settings and try again. Without it you can still do the tasks and type your answers in French, but there will be no recording.';
    });
  };
  $('#snomic', scr).onclick = function () { stopAudio = false; mute = 0; unlockAudio(); go(); };
  async function go() {
    $('#mwarn', scr).remove(); $('#srow', scr).innerHTML = '<button type="button" class="pm-link" id="sout">Stop and go to the menu</button>';
    $('#sout', scr).onclick = function () { if (!confirm('Stop Speaking? You will have to start this section again from Task 1.')) return; killAudio(); if (cut) cut(); S.speak = []; REC = []; home(); };
    var me = ++runId; function dead() { return me !== runId; }
    /* the examiner's words are also shown, in case the device has no French voice */
    function hear(who, name, text, g, acc) { $('#srec', scr).innerHTML = '<span><span class="pm-note">' + who + '</span> <span lang="fr">\u00ab\u00a0' + esc(text) + '\u00a0\u00bb</span></span>'; return speak(name, text, g, acc).then(function () { return mute > 1 ? wait(2500) : null; }); }
    async function take(task, label, q, sec) { var t = await record(sec, label); if (dead()) return; S.speak.push({ task: task, label: label, q: q, a: t.text, m: t.m, typed: t.typed, rec: !!t.blob }); REC[S.speak.length - 1] = t.blob; save(); }
    var NOTES = '<textarea class="pm-ta pm-ta-s" lang="fr" spellcheck="false" autocorrect="off" placeholder="Your notes (1 minute)" aria-label="Notes"></textarea>';
    /* Task 1 */
    $('#sh', scr).textContent = 'Speaking ' + E.t1.label + ': ' + E.t1.title;
    $('#sq', scr).innerHTML = '<p lang="fr"><b>' + esc(E.t1.task) + '</b></p><p class="pm-note">' + esc(E.t1.help) + '</p>';
    $('#scue', scr).innerHTML = '<div class="pm-cue pm-notice" lang="fr">' + E.t1.card + '</div>' + NOTES; window.scrollTo(0, 0);
    await prep(E.t1.prep, 'Preparation time'); if (dead()) return;
    await hear('The centre answers the phone:', 'eo-t1-open', E.t1.open, 'F', 'CA'); if (dead()) return;
    await take('t1', 'Task 1 (up to ' + Math.round(E.t1.speak / 60) + ' min)', E.t1.task, E.t1.speak); if (dead()) return;
    /* Task 2 */
    $('#sh', scr).textContent = 'Speaking ' + E.t2.label + ': ' + E.t2.title;
    $('#sq', scr).innerHTML = '<p class="pm-note">' + esc(E.t2.help) + '</p>';
    $('#scue', scr).innerHTML = '<div class="pm-cue" lang="fr"><p><b>' + esc(E.t2.topic) + '</b></p><p>' + esc(E.t2.task) + '</p></div>' + NOTES; window.scrollTo(0, 0);
    await prep(E.t2.prep, 'Preparation time'); if (dead()) return;
    await hear('The examiner:', 'eo-t2-open', E.t2.open, 'M', 'FR'); if (dead()) return;
    await take('t2', 'Task 2: your opinion (up to 2\u00bd min)', E.t2.topic + ' ' + E.t2.task, E.t2.speak); if (dead()) return;
    $('#sq', scr).innerHTML = ''; window.scrollTo(0, 0);
    await hear('The examiner replies:', 'eo-t2-push', E.t2.push, 'M', 'FR'); if (dead()) return;
    $('#sq', scr).innerHTML = '<p lang="fr"><b>\u00ab\u00a0' + esc(E.t2.push) + '\u00a0\u00bb</b></p>';
    await take('t2b', 'Task 2: defend your view (up to 1\u00bd min)', E.t2.push, E.t2.reply); if (dead()) return;
    await speak('eo-end', 'Merci. L\u2019épreuve d\u2019expression orale est terminée.', 'M', 'FR'); if (dead()) return;
    S.done.EO = 1; save(); results();
  }
}

/* ---------- AI marking (writing and speaking) ---------- */
function fluency() {
  var ms = S.speak.filter(function (x) { return x.m; }); if (!ms.length) return { txt: '', html: '' };
  var span = 0, words = 0, pauses = 0, longest = 0;
  ms.forEach(function (x) { span += x.m.span; words += wc(x.a); pauses += x.m.pauses; longest = Math.max(longest, x.m.longest); });
  var wpm = span >= 20 ? Math.round(words / (span / 60)) : 0, ok = wpm >= 40 && wpm <= 260;
  var txt = 'Total speaking time ' + span + 's; speech rate ' + (ok ? 'about ' + wpm + ' words per minute' : 'not measurable') + '; pauses longer than 1.5s: ' + pauses + '; longest pause ' + longest + 's.';
  var html = '<div class="pm-crit"><span>Total speaking time</span><b>' + mmss(span) + '</b><span>Speech rate</span><b>' + (ok ? wpm + ' words/min' : 'not measured') + '</b><span>Pauses over 1.5 s</span><b>' + pauses + '</b><span>Longest pause</span><b>' + longest + ' s</b></div>';
  return { txt: txt, html: html };
}
/* each answer is marked once: the result is kept with a fingerprint of the answer, so opening the results again does not send it a second time */
var AI = {}, gen = 0; /* gen changes when a section is taken again, so that late marking of old answers is ignored */
function print(t) { var h = 5381; for (var i = 0; i < t.length; i++) h = (h * 33 ^ t.charCodeAt(i)) >>> 0; return h.toString(36) + t.length; }
function aiScore(kind, prompt, text, metrics) {
  var id = kind + print(text), st = S, kept = S.ai && S.ai[kind];
  if (kept && kept.id === id) return Promise.resolve(kept.r);
  if (!AI[id]) AI[id] = askAI(kind, prompt, text, metrics).then(function (r) { st.ai = st.ai || {}; st.ai[kind] = { id: id, r: r }; save(); return r; }, function (e) { delete AI[id]; throw e; });
  return Promise.race([AI[id], wait(120000).then(function () { throw new Error('slow'); })]);
}
function askAI(kind, prompt, text, metrics) {
  return fetch('/api/french-score', { method: 'POST', headers: { 'Content-Type': 'application/json', 'x-pe-key': window.PE_KEY || '' }, body: JSON.stringify({ kind: kind, test: T.id, prompt: String(prompt).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' '), text: text, metrics: metrics || '' }) })
    .then(function (r) { if (!r.ok) throw new Error('score ' + r.status); return r.json(); })
    .then(function (r) { if (!r || !(r.nclc >= 1) || !r.criteria) throw new Error('score empty'); return r; });
}

/* ---------- Results ---------- */
function results() {
  killAudio(); stopTimer(); nav.classList.add('pm-hide'); navGo = null; secEl.textContent = 'Your results'; S.sec = ''; save();
  var co = mark(CO_ITEMS, S.ans.CO), ce = mark(CE_ITEMS, S.ans.CE);
  S.results.CO = S.done.CO ? co.n : null; S.results.CE = S.done.CE ? ce.n : null; save();
  function tile(k, n, sub, plus, id) { return '<div class="pm-band"><b id="' + id + '">' + (S.done[k] ? (n == null ? '\u2026' : 'NCLC ' + nclcTxt(n, plus)) : '\u2014') + '</b><span>' + NAME[k] + '<br><span id="' + id + 's">' + (S.done[k] ? sub : 'Not taken') + '</span></span></div>'; }
  var me = gen, hasW = !!(S.writing.t1.trim() || S.writing.t2.trim()), hasA = S.speak.some(function (x) { return x.a; });
  var busy = [S.done.EE && hasW ? 'Writing' : '', S.done.EO && hasA ? 'Speaking' : ''].filter(Boolean).join(' and ');
  var scr = screen('<div class="pm-res"><div class="pm-card pm-wide"><h1>Your estimated NCLC levels</h1><p>' + esc(user.name) + ' \u00b7 ' + esc(T.title) + '</p>' +
    '<div class="pm-bands">' + tile('CO', co.n, co.c + '/15 \u00b7 \u2248' + cefr(co.n), co.plus, 'bl') + tile('CE', ce.n, ce.c + '/15 \u00b7 \u2248' + cefr(ce.n), ce.plus, 'br') + tile('EE', null, 'AI estimate', false, 'bw') + tile('EO', null, 'AI estimate', false, 'bs') + '</div>' +
    '<p class="pm-note" id="cpn" role="status">' + (busy ? '<b>Marking your ' + busy + '. This can take up to a minute.</b>' : '') + '</p>' +
    '<div id="n7"></div>' +
    '<p class="pm-note">These are <b>estimated NCLC levels, not official TEF Canada or TCF Canada scores</b>. Listening and Reading are marked against the answer key and converted with an approximate table; this short test has no C1 questions, so it cannot show NCLC 9 or above for those skills. Writing and Speaking are estimated by AI against NCLC and CEFR descriptors. Only the real exam gives a result IRCC accepts.</p>' +
    '<div class="pm-row"><a class="pm-btn green pm-hide" id="wa" href="https://wa.me/919877714284" target="_blank" rel="noopener">Send my results to PrepEve on WhatsApp</a><button type="button" class="pm-btn ghost pm-hide" id="copy">Copy all my answers</button><button type="button" class="pm-btn ghost" id="again">Back to test menu</button></div>' +
    '<p class="pm-note">A trainer sees your writing and speaking only if you send them: the WhatsApp message includes your writing and your speaking transcript.</p></div>' +
    '<div id="eqt"></div><div id="brk"></div><div id="wfb"></div><div id="sfb"></div><div id="ans"></div></div>');
  $('#again', scr).onclick = home;

  /* breakdown and explained answers for Listening and Reading */
  var brk = '';
  [['CO', co], ['CE', ce]].forEach(function (x) {
    var k = x[0], r = x[1]; if (!S.done[k]) return;
    brk += '<div class="pm-fb"><h3>' + NAME[k] + ': ' + r.c + '/15, estimated NCLC ' + nclcTxt(r.n, r.plus) + '</h3>' + (r.cap ? '<p class="pm-note">' + esc(r.cap) + '</p>' : '') + (k === 'CO' && S.coText ? '<p class="pm-warn">You read recordings as text because this device has no French voice. Reading is easier than listening, so your real Listening level may be lower.</p>' : '') +
      '<div class="pm-tw"><table class="pm-tbl"><tr><th>By level</th><th>Right</th></tr>' + ['A2', 'B1', 'B2'].map(function (l) { return '<tr><td>' + l + (l === 'A2' ? ' (everyday French)' : l === 'B1' ? ' (independent user)' : ' (around NCLC 7\u20138)') + '</td><td>' + bar(r.lv[l]) + '</td></tr>'; }).join('') +
      '<tr><th>By question type</th><th></th></tr>' + r.tyo.map(function (t) { return '<tr><td>' + esc(t) + '</td><td>' + bar(r.ty[t]) + '</td></tr>'; }).join('') + '</table></div>' +
      '<h4>What to practise next</h4><ul>' + advice(k, r).map(function (a) { return '<li>' + a + '</li>'; }).join('') + '</ul></div>';
  });
  $('#brk', scr).innerHTML = brk;
  var ans = '';
  if (S.done.CO) ans += '<details class="pm-fb"><summary><b>Listening: answers, explanations and transcripts</b> (' + co.c + '/15)</summary>' + T.co.clips.map(function (c) {
    return '<div class="pm-exq"><h4>' + esc(c.title) + ' \u00b7 ' + esc(c.intro) + '</h4><div class="pm-trs" lang="fr">' + lines(c) + '</div>' + c.items.map(function (it) { return expl(it, S.ans.CO); }).join('') + '</div>';
  }).join('') + '</details>';
  if (S.done.CE) ans += '<details class="pm-fb"><summary><b>Reading: answers, explanations and texts</b> (' + ce.c + '/15)</summary>' + T.ce.docs.map(function (d) {
    return '<div class="pm-exq"><h4>' + esc(d.title) + ' \u00b7 ' + esc(d.type) + '</h4><details class="pm-txt"><summary>Show the text</summary><div class="pm-pass" lang="fr">' + d.html + '</div></details>' + d.items.map(function (it) { return expl(it, S.ans.CE); }).join('') + '</div>';
  }).join('') + '</details>';
  $('#ans', scr).innerHTML = ans;

  /* writing: everything is looked up inside this screen, so nothing breaks if the student has left it */
  var W = T.ee, wP = Promise.resolve();
  if (S.done.EE) {
    var w1 = S.writing.t1 || '', w2 = S.writing.t2 || '';
    $('#wfb', scr).innerHTML = '<div class="pm-fb" id="wbox"><h3>Writing</h3><p class="pm-note">Marking\u2026</p></div>';
    S.results.EE = null;
    wP = (hasW ? Promise.all([aiScore('writing_task1', W.t1.prompt + ' (' + W.t1.min + ' to ' + W.t1.max + ' words)', w1), aiScore('writing_task2', W.t2.prompt + ' (' + W.t2.min + ' to ' + W.t2.max + ' words)', w2)]) : Promise.reject(new Error('empty'))).then(function (a) {
      if (me !== gen) return;
      var n = Math.round((a[0].nclc + 2 * a[1].nclc) / 3); S.results.EE = n; save();
      $('#bw', scr).textContent = 'NCLC ' + nclcTxt(n); $('#bws', scr).textContent = 'AI estimate \u00b7 \u2248' + cefr(n);
      $('#wbox', scr).innerHTML = '<h3>Writing: estimated NCLC ' + nclcTxt(n) + '</h3>' + wrRow('Task 1', w1, W.t1, a[0]) + wrRow('Task 2', w2, W.t2, a[1]) + '<p class="pm-note">Task 2 counts twice as much as Task 1 in this estimate.</p>';
    }, function () {
      $('#bw', scr).textContent = 'Not marked'; $('#bws', scr).textContent = hasW ? 'AI marking unavailable' : 'No answer';
      $('#wbox', scr).innerHTML = '<h3>Writing was not marked</h3>' + (hasW ? '<p>Automatic marking is not available right now. Your writing is saved on this device: open your results again later, or send it to a trainer on WhatsApp.</p>' + wrRow('Task 1', w1, W.t1) + wrRow('Task 2', w2, W.t2) +
        '<h4>Check your own writing</h4><ul><li>Did you cover every point the task asks for?</li><li>Is each text within its word range?</li><li>Did you use the right register (\u00ab\u00a0vous\u00a0\u00bb for people you do not know well) and link your ideas (d\u2019abord, ensuite, cependant, donc, enfin)?</li><li>Check agreements (adjectives, past participles after \u00ab\u00a0être\u00a0\u00bb) and accents.</li></ul>' : '<p>You submitted Writing without an answer.</p>');
    });
  }
  /* speaking */
  var sP = Promise.resolve(), fl = fluency();
  var sTx = S.speak.map(function (x) { return x.label + ' \u2013 Task: ' + x.q + '\nCandidate: ' + (x.a || '(no transcript)') + (x.typed ? ' [typed by the candidate]' : ''); }).join('\n\n');
  if (S.done.EO) {
    $('#sfb', scr).innerHTML = '<div class="pm-fb" id="sbox"><h3>Speaking</h3><div id="smk"><p class="pm-note">Marking\u2026</p></div>' + fl.html + recs() + '</div>'; bindRecs(scr);
    S.results.EO = null;
    sP = (hasA ? aiScore('speaking', 'Task 1 (role-play, obtain information): ' + T.eo.t1.task + ' Advertisement: ' + T.eo.t1.card + '\nTask 2 (give and defend an opinion): ' + T.eo.t2.topic + ' ' + T.eo.t2.task + ' Examiner challenge: ' + T.eo.t2.push, sTx, fl.txt) : Promise.reject(new Error('empty'))).then(function (a) {
      if (me !== gen) return;
      S.results.EO = a.nclc; save();
      $('#bs', scr).textContent = 'NCLC ' + nclcTxt(a.nclc); $('#bss', scr).textContent = 'AI estimate \u00b7 \u2248' + cefr(a.nclc);
      $('#sbox h3', scr).textContent = 'Speaking: estimated NCLC ' + nclcTxt(a.nclc);
      $('#smk', scr).innerHTML = crit(a) + '<p class="pm-note">Marked from the transcript' + (S.speak.some(function (x) { return x.typed; }) ? ' (part of it typed by you)' : ' made by speech recognition') + '. The AI did not hear you, so pronunciation is not assessed. Play your recordings below to check it.</p>';
    }, function () {
      $('#bs', scr).textContent = 'Not marked'; $('#bss', scr).textContent = hasA ? 'AI marking unavailable' : 'No transcript';
      $('#sbox h3', scr).textContent = 'Speaking was not marked';
      $('#smk', scr).innerHTML = '<p>' + (hasA ? 'Automatic marking is not available right now. Your transcript is saved on this device: open your results again later, or send it to a trainer on WhatsApp.' : 'No words were captured. Check your microphone and use Google Chrome, or type what you say next time. You can also send your recordings to a trainer.') + '</p>';
    });
  }
  function done() {
    if (me !== gen) return;
    var est = {}; SK.forEach(function (k) { est[k] = S.done[k] && S.results[k] != null ? S.results[k] : null; });
    var sum = SK.map(function (k) { return NAME[k] + ' ' + (est[k] != null ? 'NCLC ' + nclcTxt(est[k], k === 'CO' ? co.plus : k === 'CE' && ce.plus) : S.done[k] ? 'not marked' : '-'); }).join(', ');
    if (S.results.sent !== sum) { track('done', 'French mock ' + T.id + ': ' + sum); S.results.sent = sum; save(); }
    var all4 = SK.every(function (k) { return S.done[k]; }), have = SK.filter(function (k) { return est[k] != null; });
    var below = have.filter(function (k) { return est[k] < 7; }), cls, h;
    var bonus = 'The Express Entry French bonus needs NCLC 7 in all four skills: 50 CRS points with English at CLB 5 or higher, 25 points otherwise.';
    if (all4 && have.length === 4 && !below.length) { cls = 'ok'; h = '<b>On these estimates you reach NCLC 7 in all four skills.</b> ' + bonus + ' Confirm it with the real TEF Canada or TCF Canada.'; }
    else if (below.length) { cls = 'no'; h = '<b>Not yet at NCLC 7 in every skill.</b> Below NCLC 7 on these estimates: ' + below.map(function (k) { return NAME[k] + ' (NCLC ' + nclcTxt(est[k]) + ')'; }).join(', ') + '. ' + bonus; }
    else { cls = 'wait'; h = '<b>NCLC 7 check:</b> ' + (all4 ? 'Writing or Speaking could not be marked, so the check is incomplete.' : 'take all four sections to see whether you reach NCLC 7 in every skill.') + ' ' + bonus; }
    $('#n7', scr).innerHTML = '<div class="pm-n7 ' + cls + '">' + h + '</div>';
    if (have.length) {
      var low = Math.min.apply(null, have.map(function (k) { return est[k]; })), weak = have.filter(function (k) { return est[k] === low; });
      $('#eqt', scr).innerHTML = '<div class="pm-fb"><h3>What your estimate means on the official charts</h3><div class="pm-tw"><table class="pm-tbl"><tr><th>Skill</th><th>Estimated NCLC</th><th>TEF Canada (\u00c9quivalence ancien score)</th><th>TCF Canada</th></tr>' +
        have.map(function (k) { return '<tr><td>' + NAME[k] + '</td><td>' + nclcTxt(est[k]) + ' (\u2248' + cefr(est[k]) + ')</td><td>' + eq(est[k], k, 'tef') + '</td><td>' + eq(est[k], k, 'tcf') + '</td></tr>'; }).join('') + '</table></div>' +
        '<p class="pm-note">Score ranges come from IRCC\u2019s TEF Canada and TCF Canada to NCLC charts. They show what each NCLC level means on the real exams; this practice test does not produce those scores. IRCC converts each skill on its own, so your weakest skill' + (have.length > 1 && weak.length < have.length ? ' (here: ' + weak.map(function (k) { return NAME[k]; }).join(' and ') + ')' : '') + ' decides whether you get the French bonus.</p></div>';
    }
    /* WhatsApp and copy: the answers go into the link only when it is tapped, so analytics never sees them */
    var head = 'Hi PrepEve! I ' + (all4 ? 'finished' : 'practised part of') + ' the free French practice test (TEF/TCF Canada, Test ' + NUM + ').\nEstimated NCLC (not official): ' + sum +
      (S.done.CO ? '\nListening ' + co.c + '/15' : '') + (S.done.CE ? (S.done.CO ? ', ' : '\n') + 'Reading ' + ce.c + '/15' : '');
    function body(a, b, c) {
      return (S.done.EE ? '\n\nWriting Task 1:\n' + (S.writing.t1 || '(empty)').slice(0, a) + '\n\nWriting Task 2:\n' + (S.writing.t2 || '(empty)').slice(0, b) : '') +
        (S.done.EO ? '\n\nSpeaking transcript:\n' + S.speak.map(function (x) { return x.label + ': ' + (x.a || '(nothing captured)').slice(0, c); }).join('\n') : '');
    }
    var full = head + body(1e5, 1e5, 1e5), msg = full.length <= 3500 ? full : head + body(900, 1200, 350) + '\n\n(Shortened. I can paste my full answers.)';
    $('#wa', scr).onclick = function (e) { e.preventDefault(); window.open(WA + encodeURIComponent(msg), '_blank', 'noopener'); };
    $('#copy', scr).onclick = function () {
      function no() { $('#cpn', scr).textContent = 'Your browser blocked copying.'; }
      try { navigator.clipboard.writeText(full).then(function () { $('#cpn', scr).textContent = 'Copied. Paste it into WhatsApp or an email.'; }, no); } catch (e) { no(); }
    };
    $('#cpn', scr).textContent = ''; $('#wa', scr).classList.remove('pm-hide'); $('#copy', scr).classList.toggle('pm-hide', !S.done.EE && !S.done.EO);
  }
  Promise.all([wP.catch(function () {}), sP.catch(function () {})]).then(done);
}
function bar(p) { var pc = p[1] ? Math.round(100 * p[0] / p[1]) : 0; return '<span class="pm-bar" aria-hidden="true"><i style="width:' + pc + '%"></i></span> ' + p[0] + '/' + p[1]; }
function expl(it, store) {
  var g = store[it.n], ok = g === it.a, oi = function (L) { return L ? L + '. ' + it.o['ABCD'.indexOf(L)] : 'No answer'; };
  return '<div class="pm-ex ' + (ok ? 'ok' : 'no') + '"><p><b>' + it.n + '.</b> <span lang="fr">' + esc(it.q) + '</span> <span class="pm-lvt">' + it.lvl + '</span></p><p>' + (ok ? '\u2713 ' : '\u2717 ') + 'Your answer: <span lang="fr">' + esc(oi(g)) + '</span>' + (ok ? '' : '<br>Correct answer: <span lang="fr">' + esc(oi(it.a)) + '</span>') + '</p><p class="pm-why">' + esc(it.why) + '</p></div>';
}
function advice(k, r) {
  var a = [], L = r.lv;
  if (r.c === 15) return ['All 15 right. Move on to C1-level material and full-length timed practice, because this test stops at B2.'];
  if (k === 'CO') {
    if (L.A2[0] < 4) a.push('Short everyday recordings (voicemails, announcements, weather): listen for times, places and changes of plan. Words like \u00ab\u00a0annulé\u00a0\u00bb, \u00ab\u00a0finalement\u00a0\u00bb and \u00ab\u00a0à la place\u00a0\u00bb often carry the answer.');
    if (L.B1[0] < 4) a.push('Conversations between two people: note who will do what. The answer is often in the reply to a request (\u00ab\u00a0Tu veux que\u2026\u00a0?\u00a0\u00bb, \u00ab\u00a0Par contre\u2026\u00a0\u00bb).');
    if (L.B2[0] < 4) a.push('Longer recordings (news reports, interviews): listen for the speaker\u2019s main point and conclusion, not single words. Watch for contrasts (\u00ab\u00a0en revanche\u00a0\u00bb, \u00ab\u00a0or\u00a0\u00bb) and for past versus present (\u00ab\u00a0repartait\u00a0\u00bb versus \u00ab\u00a0décident de rester\u00a0\u00bb).');
    a.push('Read the transcripts below and say them aloud, then listen to French radio or podcasts for 20 minutes a day.');
  } else {
    if (L.A2[0] < 4) a.push('Notices, small ads and messages: find the one detail the question asks for (when, how, who) and check it against the exact words.');
    if (L.B1[0] < 4) a.push('Emails and practical texts: find the purpose in the first lines, then match each question to one part of the text (\u00ab\u00a0la matinée\u00a0\u00bb, \u00ab\u00a0l\u2019après-midi\u00a0\u00bb, \u00ab\u00a0toutefois\u00a0\u00bb).');
    if (L.B2[0] < 4) a.push('Articles and opinion texts: identify the writer\u2019s position, the limits they mention and what their images or quotes mean. Wrong options often exaggerate (\u00ab\u00a0partout\u00a0\u00bb, \u00ab\u00a0obligatoire\u00a0\u00bb) or reverse the writer\u2019s view.');
    a.push('Time yourself: the real exams give you about 1\u00bd minutes per reading question, and the hardest questions come last.');
  }
  return a;
}
function wrRow(lab, text, t, ai) {
  var n = wc(text), inR = n >= t.min && n <= t.max;
  return '<h4>' + lab + (ai ? ': estimated NCLC ' + nclcTxt(ai.nclc) + ' (\u2248' + cefr(ai.nclc) + ')' : '') + '</h4><p class="pm-note">' + n + ' words ' + (inR ? '\u2713 within ' : '\u2717 outside ') + t.min + '\u2013' + t.max + '</p>' + (ai ? crit(ai) : '');
}
function crit(o) { return '<div class="pm-crit">' + Object.keys(o.criteria || {}).map(function (k) { return '<span>' + esc(k) + '</span><b>NCLC ' + esc(o.criteria[k]) + '</b>'; }).join('') + '</div><ul>' + (o.feedback || []).map(function (f) { return '<li>' + esc(nb(f)) + '</li>'; }).join('') + '</ul>'; }
function ext(type) { return /mp4|aac|m4a/.test(type) ? 'm4a' : /ogg/.test(type) ? 'ogg' : /wav/.test(type) ? 'wav' : 'webm'; }
function recs() {
  var h = '<h4>Your recordings</h4><p class="pm-note">Your recordings stay on this device. They are not uploaded, and they are lost when you close or reload this page, so download or share them now if you want to keep them.</p>';
  h += S.speak.map(function (x, i) {
    var b = REC[i], url = b ? URL.createObjectURL(b) : '';
    return '<div class="pm-recp"><p><b>' + esc(x.label) + '</b></p>' + (b ? '<audio controls preload="metadata" src="' + url + '"></audio> <a class="pm-dl" href="' + url + '" download="prepeve-french-speaking-' + x.task + '.' + ext(b.type) + '">Download</a>' : '<p class="pm-note">' + (x.rec ? 'This recording was deleted when the page was closed or reloaded.' : 'Nothing was recorded for this answer: the microphone was off or blocked.') + '</p>') +
      '<div class="pm-trs" lang="fr"><p>' + esc(x.a || '(nothing captured)') + '</p></div></div>';
  }).join('');
  return h + (REC.some(Boolean) ? '<div class="pm-row"><button type="button" class="pm-btn ghost" id="share">Share or save my recordings</button></div>' : '');
}
function bindRecs(scr) {
  var b = $('#share', scr); if (!b) return;
  b.onclick = function () {
    var files = S.speak.map(function (x, i) { var bl = REC[i], t = bl && (bl.type || 'audio/webm').split(';')[0]; try { return bl ? new File([bl], 'prepeve-french-speaking-' + x.task + '.' + ext(t), { type: t }) : null; } catch (e) { return null; } }).filter(Boolean);
    function dl() { $$('.pm-dl', scr).forEach(function (a, k) { setTimeout(function () { a.click(); }, k * 700); }); }
    if (files.length && navigator.canShare && navigator.canShare({ files: files })) navigator.share({ files: files, title: 'My French speaking practice' }).catch(function (e) { if (e.name !== 'AbortError') dl(); }); else dl();
  };
}

/* ---------- lead tracking ---------- */
function track(stage, sum) {
  if (PRIV) return;
  if (typeof window.gtag === 'function') window.gtag('event', stage === 'start' ? 'mock_test_start' : 'mock_test_complete', { test_id: T.id });
  /* the sign-up page has already saved the lead, so only the result adds a row */
  if (stage === 'start' || !user.phone) return;
  var url = SHEET + '?name=' + encodeURIComponent(user.name) + '&phone=' + encodeURIComponent(user.phone) + '&band=' + encodeURIComponent(sum) + '&source=' + encodeURIComponent('french-mock-test-' + NUM) + '&t=' + Date.now();
  try { fetch(url, { method: 'GET', mode: 'no-cors', keepalive: true }).catch(function () {}); } catch (e) {}
}

window.addEventListener('beforeunload', function (e) { if ((S.sec && !S.done[S.sec]) || REC.some(Boolean)) { e.preventDefault(); e.returnValue = ''; } });
if (S.sec === 'CE' && !S.done.CE) reading(); else if (S.sec === 'EE' && !S.done.EE) writing(); else if (S.sec === 'CO' && !S.done.CO) listening(); else if (S.sec === 'EO' && !S.done.EO) speaking(); else home();
});
