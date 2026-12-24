/* PrepEve CELPIP practice test engine.
   Data comes from window.PE_TEST (see test1.js). Runs after the private access gate when /assets/mock/gate.js is loaded. */
(window.PE_GATE || Promise.resolve()).then(function boot() {
'use strict';
var PRIV = !!window.PE_PRIVATE, HUB = PRIV ? '/practice-room' : '/celpip-mock-test', START = '/celpip-mock-test/start', NUM = String(window.PE_TEST.id).replace(/\D/g, '');
var T = window.PE_TEST, $ = function (s, r) { return (r || document).querySelector(s); };
var SHEET = 'https://script.google.com/macros/s/AKfycbxV6D1QlPWjlPg7QNH4RBQb3PoyisOElpEaKW_mbFkVkyeBfIJKPi7eiGfO42jUSTYLzg/exec';
var WA = 'https://wa.me/919877714284?text=';
var KEY = (PRIV ? 'pe_room_' : 'pe_') + String(T.id).replace(/-/g, '_');
/* Launch-time gate (name + WhatsApp, set on the landing page). Skipped while the test is private. */
var user = {}; try { user = JSON.parse(localStorage.getItem('pe_mock_user') || '{}'); } catch (e) {}
if (PRIV) user = { name: 'Tester', phone: '' };
if (!user || typeof user !== 'object') user = {};
/* browsers that block storage come from the sign-up page with ?go=1 */
if (!user.name && /[?&]go=1/.test(location.search)) user = { name: 'Guest', phone: '' };
if (!user.name) { location.replace(START + '?need=1&t=' + NUM); return; }

/* lp = recording reached in Listening, lq = 1 while its questions are open, rp / wp = Reading part / Writing task reached, ai = marked answers */
function blank() { return { sec: '', ans: { L: {}, R: {} }, writing: {}, speak: [], done: {}, left: {}, lp: 0, lq: 0, rp: 0, wp: 0, results: {}, ai: {} }; }
var S = blank();
try { var saved = JSON.parse(localStorage.getItem(KEY) || 'null'); if (saved && saved.ans && saved.ans.L && saved.ans.R) Object.keys(saved).forEach(function (k) { S[k] = saved[k]; }); } catch (e) {}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
var REC = [];          /* speaking recordings: kept in memory only, never uploaded */
var runId = 0;         /* every section run gets a token; an old loop or timer stops as soon as the token changes */

var main = $('#pm-main'), nav = $('#pm-nav'), timerEl = $('#pm-timer'), secEl = $('#pm-sec');
timerEl.setAttribute('aria-live', 'off');   /* a screen reader must not read out every second */
$('#pm-cand').textContent = 'Candidate: ' + user.name;
var logo = $('.pm-logo'); if (logo) logo.href = HUB;
function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
var tmpEl = document.createElement('div');
function plain(html) { tmpEl.innerHTML = String(html || '').replace(/<\/(p|li|div|h4)>/g, '\n').replace(/<br\s*\/?>/g, '\n'); return tmpEl.textContent.replace(/\n{3,}/g, '\n\n').trim(); }
function wc(t) { return (String(t || '').trim().match(/\S+/g) || []).length; }
function mmss(s) { s = Math.max(0, Math.round(s)); return Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); }
function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
/* each screen gets a fresh wrapper, so listeners never leak from one screen to the next */
function screen(html) { main.innerHTML = '<div id="pm-scr">' + html + '</div>'; window.scrollTo(0, 0); return $('#pm-scr'); }
function L(i) { return 'ABCDE'[i]; }
function warn(msg) { return msg ? '<p class="pm-warn" role="status">' + msg + '</p>' : ''; }
var UP = 'Time is up. Your answers for this section are submitted.';
/* keep the phone screen on while a recording plays or the student speaks */
var lock = null;
function awake(on) {
  try {
    if (!on) { if (lock) lock.release(); lock = null; }
    else if (!lock || lock.released) navigator.wakeLock.request('screen').then(function (w) { if (S.sec) lock = w; else w.release(); }, function () {});
  } catch (e) {}
}

/* ---------- timer ---------- */
var tick = null;
function startTimer(key, secs, onEnd, low) {
  clearInterval(tick);
  if (S.left[key] == null) S.left[key] = secs;
  low = low || (secs > 900 ? 300 : 60);
  function draw() { timerEl.textContent = mmss(S.left[key]); timerEl.classList.toggle('low', S.left[key] <= low); }
  draw();
  tick = setInterval(function () { S.left[key]--; draw(); if (S.left[key] % 10 === 0) save(); if (S.left[key] <= 0) { clearInterval(tick); onEnd(); } }, 1000);
}
function stopTimer() { clearInterval(tick); timerEl.textContent = ''; timerEl.classList.remove('low'); }

/* ---------- level tables: the lowest mark of each range in the approximate chart on celpip.ca (out of 38), also shown on /celpip-mock-test ---------- */
var L_TAB = [[35, 10], [33, 9], [30, 8], [27, 7], [22, 6], [17, 5], [11, 4], [7, 3]];
var R_TAB = [[33, 10], [31, 9], [28, 8], [24, 7], [19, 6], [15, 5], [10, 4], [8, 3]];
function levelFrom(raw, total, tab) { var eq = Math.round(raw / total * 38); for (var i = 0; i < tab.length; i++) if (eq >= tab[i][0]) return tab[i][1]; return 0; }
/* CELPIP reports everything below level 3 as M (minimal), and the chart does not separate 10, 11 and 12 */
function lvTxt(v) { return v == null ? '\u2014' : v < 3 ? 'M' : v >= 10 ? '10+' : String(v); }
function clbTxt(v) { return v == null ? '' : v < 4 ? 'below CLB 4' : v >= 10 ? 'CLB 10+' : 'CLB ' + v; }

/* ---------- items ---------- */
function lItems() { var a = []; T.listening.parts.forEach(function (p) { p.sections.forEach(function (s) { s.qs.forEach(function (q) { a.push({ part: p, it: q, kind: 'mcq' }); }); }); }); return a; }
function rItems() { var a = []; T.reading.parts.forEach(function (p) { p.groups.forEach(function (g) { g.items.forEach(function (q) { a.push({ part: p, it: q, kind: g.type }); }); }); }); return a; }
function optText(x, letter) { if (!letter) return ''; if (x.kind === 'para') return letter === 'E' ? 'E (not given)' : 'Paragraph ' + letter; var i = 'ABCD'.indexOf(letter); return letter + '. ' + plain(x.it.o[i]); }

/* ---------- question rendering ---------- */
function selOpts(o, v) { return '<option value=""></option>' + o.map(function (t, i) { return '<option value="' + L(i) + '"' + (v === L(i) ? ' selected' : '') + '>' + t + '</option>'; }).join(''); }
function renderGroup(g, store) {
  var h = '<div class="pm-g"><p class="ins">' + g.ins + '</p>';
  if (g.type === 'cloze') {
    var by = {}; g.items.forEach(function (it) { by[it.n] = it; });
    h += g.html.replace(/\[\[(\d+)\]\]/g, function (m, n) { return '<span class="pm-blank"><span class="qn">' + n + '</span><select class="pm-sel" data-q="' + n + '" aria-label="Blank ' + n + '">' + selOpts(by[n].o, store[n]) + '</select></span>'; });
  } else if (g.type === 'para') {
    g.items.forEach(function (it) { h += '<div class="pm-q"><span class="qn">' + it.n + '</span>' + it.q + '<div><select class="pm-sel" data-q="' + it.n + '" aria-label="Question ' + it.n + '">' + selOpts(['A', 'B', 'C', 'D', 'E (not given)'], store[it.n]) + '</select></div></div>'; });
  } else {
    g.items.forEach(function (it) { h += '<div class="pm-q"><span class="qn">' + it.n + '</span>' + it.q + '<div><select class="pm-sel pm-wide" data-q="' + it.n + '" aria-label="Question ' + it.n + '">' + selOpts(it.o, store[it.n]) + '</select></div></div>'; });
  }
  return h + '</div>';
}
function renderRadios(qs, store) {
  return qs.map(function (it) {
    return '<div class="pm-q"><span class="qn">' + it.n + '</span>' + it.q + '<div class="opts">' + it.o.map(function (o, i) {
      return '<label><input type="radio" name="q' + it.n + '" data-q="' + it.n + '" value="' + L(i) + '"' + (store[it.n] === L(i) ? ' checked' : '') + '> <span>' + o + '</span></label>'; }).join('') + '</div></div>';
  }).join('');
}
function bindInputs(root, store, onAny) {
  function f(e) { var q = e.target.getAttribute('data-q'); if (!q) return; store[q] = e.target.value; save(); if (onAny) onAny(); }
  root.addEventListener('change', f); root.addEventListener('input', f);
}
function drawNav(nums, store) {
  var bs = nav.querySelectorAll('[data-go]');
  /* same questions: only change the classes, so a tap is never lost and the bar does not jump */
  if (bs.length === nums.length && bs[0].getAttribute('data-go') === String(nums[0])) {
    [].forEach.call(bs, function (b, i) { b.classList.toggle('ans', !!store[nums[i]]); }); nav.classList.remove('pm-hide'); return;
  }
  nav.innerHTML = '<button type="button" class="pm-totext" data-top="1">Text</button><div class="pm-nums">' + nums.map(function (n) { return '<button type="button" data-go="' + n + '" class="' + (store[n] ? 'ans' : '') + '">' + n + '</button>'; }).join('') + '</div>';
  nav.classList.remove('pm-hide');
}
nav.addEventListener('click', function (e) {
  if (e.target.hasAttribute('data-top')) { window.scrollTo({ top: 0, behavior: 'smooth' }); return; }   /* phones: back to the reading text */
  var n = e.target.getAttribute('data-go'); if (!n) return;
  var el = document.querySelector('#pm-scr [data-q="' + n + '"]'); if (el) { el.scrollIntoView({ block: 'center', behavior: 'smooth' }); setTimeout(function () { el.focus(); }, 300); }
});

/* ---------- audio: recorded file if present, otherwise browser speech ---------- */
var synth = window.speechSynthesis, voices = [], stopAudio = false, mute = 0;
function loadVoices() { voices = synth ? synth.getVoices() : []; }
if (synth) { loadVoices(); if (synth.addEventListener) synth.addEventListener('voiceschanged', loadVoices); else synth.onvoiceschanged = loadVoices; }
var FEM = /female|samantha|victoria|karen|moira|tessa|zira|aria|jenny|michelle|emma|ava|allison|susan|serena|libby|sonia|hazel|fiona|kate|linda|heather|joanna|salli|kimberly|ivy|clara|sara|veena|google us english/i;
var MAL = /(^|[^e])male|daniel|alex\b|fred|david|mark|guy|ryan|george|arthur|oliver|thomas|aaron|eric|christopher|andrew|brian|james|liam|matthew|justin|joey|rishi|ravi/i;
function pickVoice(g, idx) {
  var rank = function (v) { return /^en[-_]CA/i.test(v.lang) ? 0 : /^en[-_]US/i.test(v.lang) ? 1 : /^en[-_](GB|AU|IE|NZ)/i.test(v.lang) ? 2 : /^en/i.test(v.lang) ? 3 : 9; };
  var en = voices.filter(function (v) { return rank(v) < 9; }).sort(function (a, b) { return rank(a) - rank(b); });
  var pool = en.filter(function (v) { return g === 'F' ? FEM.test(v.name) && !/\bmale/i.test(v.name.replace(/female/i, '')) : MAL.test(v.name) && !/female/i.test(v.name); });
  if (pool.length) return pool[idx % pool.length];
  return en.length ? en[((g === 'F' ? 0 : 1) + 2 * idx) % en.length] : null;   /* names that do not say (Android): two speakers still get two voices */
}
function hasVoice() { return voices.some(function (v) { return /^en/i.test(v.lang); }); }
function aliveFn(me) { return function () { return !stopAudio && me === runId; }; }
function say(text, g, idx, alive) {
  alive = alive || function () { return !stopAudio; };
  return new Promise(function (res) {
    if (!synth) return res();
    var parts = String(text).replace(/\b(Mr|Mrs|Ms|Dr)\./g, '$1').match(/[^.!?…]+[.!?…]*[”"]?\s*/g) || [text], i = 0, again = 0;
    (function next() {
      if (!alive() || mute || i >= parts.length) return res();
      var u = new SpeechSynthesisUtterance(parts[i++].trim()), vo = pickVoice(g, idx || 0);
      if (again) vo = voices.filter(function (v) { return v.localService && /^en/i.test(v.lang); })[0] || vo;   /* second try: a voice that needs no internet */
      if (vo) u.voice = vo; u.lang = vo ? vo.lang : 'en-CA'; u.rate = 0.97;
      u.pitch = g === 'F' ? 1.08 + 0.08 * (idx || 0) : 0.88 - 0.08 * (idx || 0);
      /* no sound within 6 seconds, or an error: try the sentence once more, then give up (mute = 1) and let the screen say so */
      var done = false, guard = setTimeout(bad, 6000);
      function fin() { if (done) return; done = true; clearTimeout(guard); again = 0; next(); }
      function bad() { if (done) return; done = true; clearTimeout(guard); if (!alive()) return res(); if (again++) mute = 1; else { i--; synth.cancel(); } setTimeout(next, 250); }
      u.onstart = function () { clearTimeout(guard); if (!done) guard = setTimeout(fin, 5000 + parts[i - 1].length * 130); };   /* some browsers forget to say that a sentence has ended */
      u.onend = fin; u.onerror = function (e) { if (e && /^(canceled|interrupted)$/.test(e.error)) fin(); else bad(); }; synth.speak(u);
    })();
  });
}
var player = new Audio(); player.preload = 'auto';
function unlockAudio() {
  try { player.src = '/assets/mock-celpip/audio/silence.mp3'; var p = player.play(); if (p) p.catch(function () {}); } catch (e) {}
  try { if (synth) { synth.cancel(); var u = new SpeechSynthesisUtterance(' '); u.volume = 0; synth.speak(u); } } catch (e) {}
}
function silenceAll() { stopAudio = true; runId++; if (synth) synth.cancel(); try { player.pause(); } catch (e) {} }
function voiceIdx(speakers) { var seen = { F: 0, M: 0 }, map = {}; Object.keys(speakers).forEach(function (k) { var g = speakers[k].g; map[k] = seen[g]++; }); return map; }
function speakLines(script, speakers, onProg, alive) {
  var map = voiceIdx(speakers);
  return script.reduce(function (pr, line, i) {
    return pr.then(function () { if (!alive()) return; var sp = speakers[line[0]] || { g: 'M' }; return say(line[1], sp.g, map[line[0]], alive).then(function () { if (alive() && onProg) onProg((i + 1) / script.length); return wait(280); }); });
  }, Promise.resolve());
}
function playClip(clip, script, speakers, onProg, alive) {
  if (!T.audio) return speakLines(script, speakers, onProg, alive);
  return new Promise(function (res) {
    var done = false, slow = setTimeout(fallback, 12000);
    function clear() { clearTimeout(slow); player.ontimeupdate = player.onended = player.onerror = null; }
    function fallback() { if (done) return; done = true; clear(); try { player.pause(); } catch (e) {} speakLines(script, speakers, onProg, alive).then(res); }
    player.ontimeupdate = function () { clearTimeout(slow); if (!alive()) { done = true; clear(); player.pause(); return res(); } if (player.duration && onProg) onProg(player.currentTime / player.duration); };
    player.onended = function () { if (done) return; done = true; clear(); if (onProg) onProg(1); res(); };
    player.onerror = fallback;
    player.src = (/^(n\d|check)$/.test(clip) ? T.audio.replace(/t\d+\/$/, '') : T.audio) + clip + '.mp3';
    var p = player.play(); if (p) p.catch(fallback);
  });
}
/* the part instructions (n1 to n4) and the sound check are shared by all tests */
function shared(clip, text, g, idx, alive) { return T.audio ? playClip(clip, [['X', text]], { X: { g: g } }, null, alive) : say(text, g, idx, alive); }
function narrate(text, alive, n) { return shared('n' + n, text, T.listening.narrator.g, 1, alive); }

/* ---------- home ---------- */
var SECS = [['L', 'Listening', 'Parts 1\u20134 of 6 \u00b7 24 questions \u00b7 about 25 min'], ['R', 'Reading', 'All 4 parts \u00b7 38 questions \u00b7 43 min'], ['W', 'Writing', 'Both tasks \u00b7 27 + 26 min'], ['S', 'Speaking', 'Tasks 1\u20134 of 8 \u00b7 about 8 min']];
var RUN = {};
function redo(k) {
  delete S.done[k]; delete S.results[k]; S.results.sent = 0;
  Object.keys(S.left).forEach(function (x) { if (x.charAt(0) === k) delete S.left[x]; });
  if (k === 'L') { S.ans.L = {}; S.lp = 0; S.lq = 0; }
  if (k === 'R') { S.ans.R = {}; S.rp = 0; }
  if (k === 'W') { S.writing = {}; S.wp = 0; }
  if (k === 'S') { S.speak = []; REC = []; }
  save();
}
/* a section that was left before the end */
function begun(k) { return !S.done[k] && (k === 'L' ? S.lp > 0 || S.lq > 0 : k === 'S' ? S.speak.length > 0 : S.left[k + '0'] != null); }
function leave() { home('Your answers are saved. The clock stops until you come back to this section.'); }
function home(msg) {
  S.sec = ''; stopTimer(); silenceAll(); releaseMic(); awake(false); save(); nav.classList.add('pm-hide'); secEl.textContent = '';
  var next = SECS.filter(function (s) { return !S.done[s[0]]; })[0], any = Object.keys(S.done).length, some = any || SECS.some(function (s) { return begun(s[0]); });
  screen('<div class="pm-card">' + warn(typeof msg === 'string' ? msg : '') + '<h2 class="pm-h">' + esc(T.title) + '</h2>' +
    '<p>This practice test follows the computer-delivered <b>CELPIP-General</b> test: the same task types, the same order and the same time limits for Reading, Writing and Speaking. You cannot go back to a part once you leave it.</p>' +
    '<p class="pm-warn"><b>It is shorter than the real test.</b> It has Listening Parts 1\u20134 (24 of the real 38 questions), all 4 Reading parts, both Writing tasks and Speaking Tasks 1\u20134 (4 of the real 8). It takes about 2 hours 10 minutes; the real test takes about 3 hours.</p>' +
    '<div class="pm-choice pm-secs">' + SECS.map(function (s) { var d = S.done[s[0]]; return '<div class="pm-sec"><span class="pm-sec-i" aria-hidden="true">' + (d ? '\u2705' : '\u25cb') + '</span><span class="pm-sec-t"><b>' + s[1] + '</b><br><span class="pm-note">' + s[2] + '</span></span><button type="button" class="pm-btn ' + (d ? 'ghost' : '') + ' pm-sm" data-sec="' + s[0] + '">' + (d ? 'Redo' : begun(s[0]) ? 'Continue' : 'Practise') + '</button></div>'; }).join('') + '</div>' +
    '<div class="pm-row">' + (next ? '<button class="pm-btn" id="go">' + (some ? 'Continue full test: ' : 'Start full test: ') + next[1] + '</button>' : '') +
    (any ? '<button class="pm-btn ' + (next ? 'ghost' : '') + '" id="res">See my results</button>' : '') + (some ? '<button class="pm-btn ghost" id="reset">Start again</button>' : '') + '</div>' +
    '<p class="pm-note" style="margin-top:16px">Listening needs your speakers and Speaking needs your microphone. Google Chrome on a laptop or an Android phone works best. Your answers are saved in this browser until you finish.</p></div>');
  function begin(k) { if (!S.began) { S.began = 1; track('start'); } RUN[k](); }
  [].forEach.call(document.querySelectorAll('[data-sec]'), function (b) { b.onclick = function () {
    var k = b.getAttribute('data-sec');
    if (S.done[k]) { if (!confirm('Redo ' + b.closest('.pm-sec').querySelector('b').textContent + '? Your earlier answers for it will be cleared.')) return; redo(k); }
    begin(k);
  }; });
  var go = $('#go'), rs = $('#reset'), re = $('#res');
  if (go) go.onclick = function () { begin(next[0]); };
  if (rs) rs.onclick = function () { if (confirm('Delete all your answers and start again?')) { S = blank(); REC = []; try { localStorage.removeItem(KEY); } catch (e) {} home(); } };
  if (re) re.onclick = results;
}
function afterSection(k, msg) { stopTimer(); awake(false); S.done[k] = 1; S.sec = ''; save(); if (SECS.every(function (s) { return S.done[s[0]]; })) results(msg); else home(msg); }

/* ---------- Listening ---------- */
function listening() {
  silenceAll(); S.sec = 'L'; save(); secEl.textContent = 'Listening'; nav.classList.add('pm-hide'); stopTimer();
  if (!synth && !T.audio) { screen('<div class="pm-card"><h2 class="pm-h">Audio is not available in this browser</h2><p>Please open this test in Google Chrome to take the Listening section.</p><div class="pm-row"><button class="pm-btn ghost" id="back">Back to test menu</button></div></div>'); $('#back').onclick = home; return; }
  var back = begun('L');
  screen('<div class="pm-card"><h2 class="pm-h">Listening</h2>' + (back ? warn('You stopped at recording ' + (S.lp + 1) + ' of ' + recordings().length + '. ' + (S.lq ? 'Its questions are still open.' : 'It plays again from the start.')) : '') + '<ul class="pm-list"><li>This practice test has <b>Parts 1 to 4</b> of the real test\u2019s 6 Listening parts: 24 questions.</li><li>Each recording plays <b>once</b>.</li><li>The questions appear <b>after</b> each recording. Here you read each set of questions together. In the real test, Parts 1 to 3 play each question aloud, one at a time, with about 30 seconds each.</li><li>You cannot go back to an earlier part.</li></ul><p class="pm-note">Turn your volume up. If you cannot hear the sample sentence, check your speakers before you start.</p><p class="pm-note" id="vmsg" role="status"></p><div class="pm-row"><button class="pm-btn ghost" id="vt">Play a sample sentence</button><button class="pm-btn" id="ls">' + (back ? 'Continue' : 'Start') + ' Listening</button><button type="button" class="pm-link" id="lback">Back to test menu</button></div></div>');
  function vmsg(m) { var e = $('#vmsg'); if (e) { e.textContent = m; e.className = m ? 'pm-warn' : 'pm-note'; } }
  if (!T.audio) setTimeout(function () { loadVoices(); if (!hasVoice()) vmsg('We could not find an English voice in this browser. Play the sample sentence first. If you hear nothing, open this test in Google Chrome.'); }, 1500);
  $('#vt').onclick = function () {
    unlockAudio(); stopAudio = false; mute = 0; vmsg('');
    shared('check', 'This is a sound check. If you can hear this clearly, you are ready to start.', 'F', 0, aliveFn(++runId)).then(function () { if (mute) vmsg('The sample did not play, so the recordings will not play either. Turn off silent mode, or open this test in Google Chrome.'); });
  };
  $('#ls').onclick = function () { unlockAudio(); runListening(); };
  $('#lback').onclick = home;
}
function recordings() { var a = []; T.listening.parts.forEach(function (p) { p.sections.forEach(function (sec, si) { a.push({ p: p, sec: sec, si: si }); }); }); return a; }
/* the way out while a recording plays or its questions are open */
var OUT = '<div class="pm-row"><button type="button" class="pm-link" id="lout">Stop and go to the menu</button></div>';
function bindOut() {
  $('#lout').onclick = function () { if (confirm(S.lq ? 'Go to the menu? Your answers are saved and the clock stops. You can continue from here later.' : 'Stop Listening? Your answers are saved. When you come back, this recording plays again from the start.')) leave(); };
}
function runListening() {
  stopAudio = false; mute = 0; var me = ++runId, alive = aliveFn(me), list = recordings(), from = S.lp || 0, asked = S.lq, late = '', seq = Promise.resolve();
  list.forEach(function (x, n) {
    if (n < from) return;
    var p = x.p, sec = x.sec, label = p.title + (p.sections.length > 1 ? ' \u00b7 Section ' + (x.si + 1) + ' of ' + p.sections.length : ''), only = asked && n === from;   /* only = back at open questions, no recording */
    seq = seq.then(function () {
      if (!alive()) return; S.lp = n; S.lq = only ? 1 : 0; save(); awake(true);
      if (only || x.si) return;
      screen('<div class="pm-card pm-listen">' + warn(late) + '<p class="pm-eye">Listening</p><h2 class="pm-h">' + p.title + '</h2><p>' + p.intro.replace(/^Listening Part \d: [^.]+\. /, '') + '</p><div class="pm-audio"><span class="dot"></span><span>' + 'Instructions playing\u2026' + '</span></div>' + OUT + '</div>');
      bindOut(); late = '';
      return narrate(p.intro, alive, T.listening.parts.indexOf(p) + 1).then(function () { return wait(600); });
    }).then(function () {
      if (!alive() || only || mute) return;
      screen('<div class="pm-card pm-listen">' + warn(late) + '<p class="pm-eye">' + label + '</p><h2 class="pm-h">Listen</h2><p>' + p.context + '</p><div class="pm-audio"><span class="dot"></span><span>Recording playing. It plays once. The questions appear when it ends.</span></div><div class="pm-prog" aria-hidden="true"><i id="lprog"></i></div><p class="pm-note">Recording ' + (n + 1) + ' of ' + list.length + '</p>' + OUT + '</div>');
      bindOut(); late = '';
      return wait(1200).then(function () { return playClip(sec.clip, sec.script, p.speakers, function (f) { var b = $('#lprog'); if (b) b.style.width = Math.round(f * 100) + '%'; }, alive); });
    }).then(function () {
      if (!alive()) return;
      if (mute) return noSound();
      return askListening(sec, label, alive).then(function (up) { if (!alive()) return; late = up ? 'Time is up for the last questions. Your answers are saved.' : ''; S.lp = n + 1; S.lq = 0; save(); });
    });
  });
  seq.then(function () { if (alive()) afterSection('L', late ? UP : ''); });
}
/* never show questions about a recording that nobody heard */
function noSound() {
  runId++; awake(false);
  screen('<div class="pm-card"><h2 class="pm-h">The recording did not play</h2><p>Your browser did not play any sound. Your answers so far are saved.</p><ul class="pm-list"><li>Turn your volume up and turn off silent mode.</li><li>Close other apps that use sound, then press Try again.</li><li>If it still does not play, open this test in Google Chrome.</li></ul><div class="pm-row"><button class="pm-btn" id="lagain">Try again</button><button class="pm-btn ghost" id="back">Back to test menu</button></div></div>');
  $('#lagain').onclick = function () { unlockAudio(); runListening(); };
  $('#back').onclick = home;
}
function askListening(sec, label, alive) {
  return new Promise(function (res) {
    S.lq = 1; save();
    var root = screen('<div class="pm-card pm-qcard"><p class="pm-eye">' + label + '</p><h2 class="pm-h">Answer the questions</h2><p class="pm-note">Choose the best answer to each question. The timer at the top shows the time left for this set.</p>' + renderRadios(sec.qs, S.ans.L) + '<div class="pm-row"><button class="pm-btn" id="lnext">Next</button></div>' + OUT + '</div>');
    bindInputs(root, S.ans.L); bindOut();
    var done = false;
    function go(up) { if (done || !alive()) return; done = true; stopTimer(); res(up); }
    $('#lnext').onclick = function () {
      var miss = sec.qs.filter(function (q) { return !S.ans.L[q.n]; }).length;
      if (miss && !confirm(miss + ' question' + (miss > 1 ? 's are' : ' is') + ' not answered. Move on anyway? You cannot come back.')) return;
      go(false);
    };
    startTimer('L' + sec.clip, sec.answerSecs, function () { go(true); }, 20);
  });
}
RUN.L = listening;

/* ---------- Reading ---------- */
function reading() { silenceAll(); S.sec = 'R'; save(); readingPart(S.rp || 0); }
function readingPart(i, msg) {
  var parts = T.reading.parts, p = parts[i], me = runId; S.rp = i; save();
  secEl.textContent = 'Reading \u00b7 Part ' + (i + 1) + ' of ' + parts.length;
  var nums = []; p.groups.forEach(function (g) { g.items.forEach(function (it) { nums.push(it.n); }); });
  var root = screen(warn(msg) + '<p class="pm-eye pm-pad">Reading ' + p.title + ' \u00b7 ' + p.mins + ' minutes</p><div class="pm-split"><div><div class="pm-pass"><h3>' + p.heading + '</h3>' + p.text + '</div></div><div>' +
    p.groups.map(function (g) { return renderGroup(g, S.ans.R); }).join('') +
    '<div class="pm-row"><button class="pm-btn" id="rnext">' + (i < parts.length - 1 ? 'Next part' : 'Submit Reading') + '</button><button type="button" class="pm-link" id="rout">Save and go to the menu</button></div></div></div>');
  $('#rout').onclick = leave;
  bindInputs(root, S.ans.R, function () { drawNav(nums, S.ans.R); });
  drawNav(nums, S.ans.R);
  var done = false;
  function go(up) { if (done || me !== runId) return; done = true; stopTimer(); if (i < parts.length - 1) readingPart(i + 1, up ? 'Time is up for Part ' + (i + 1) + '. Your answers are saved.' : ''); else afterSection('R', up ? UP : ''); }
  $('#rnext').onclick = function () {
    var miss = nums.filter(function (n) { return !S.ans.R[n]; }).length;
    if (!confirm((miss ? miss + ' question' + (miss > 1 ? 's are' : ' is') + ' not answered. ' : '') + 'You cannot come back to this part. Continue?')) return;
    go(false);
  };
  startTimer('R' + i, p.mins * 60, function () { go(true); });
}
RUN.R = reading;

/* ---------- Writing ---------- */
function writing() { silenceAll(); S.sec = 'W'; save(); nav.classList.add('pm-hide'); writingTask(S.wp || 0); }
function writingTask(i, msg) {
  var w = T.writing[i], me = runId; S.wp = i; save();
  secEl.textContent = 'Writing \u00b7 Task ' + (i + 1) + ' of ' + T.writing.length;
  screen(warn(msg) + '<p class="pm-eye pm-pad">Writing ' + w.title + ' \u00b7 ' + w.mins + ' minutes</p><div class="pm-wr"><div class="pm-pass">' + w.prompt + '</div><div><textarea class="pm-ta" id="wta" lang="en-CA" spellcheck="true" autocomplete="off" autocorrect="off" autocapitalize="off" aria-label="Your answer"></textarea><div class="pm-wc" id="wwc"></div><p class="pm-note" id="wpn">Spell-check is on, as in the real test. You can move your own text with copy and paste, but you cannot paste text from outside.</p><div class="pm-row"><button class="pm-btn" id="wnext">' + (i < T.writing.length - 1 ? 'Next task' : 'Submit Writing') + '</button><button type="button" class="pm-link" id="wout">Save and go to the menu</button></div></div></div>');
  $('#wout').onclick = leave;
  var ta = $('#wta'), own = '';
  ta.value = S.writing[w.id] || '';
  function upd() { var n = wc(ta.value), el = $('#wwc'); el.textContent = 'Word count: ' + n + (n < w.min ? '  \u00b7 aim for ' + w.min + '\u2013' + w.max : n > w.max ? '  \u00b7 over ' + w.max + ': keep it close to the limit' : ''); el.classList.toggle('pm-ok', n >= w.min && n <= w.max); }
  ta.oninput = function () { S.writing[w.id] = ta.value; upd(); save(); };
  function grab() { own = ta.value.substring(ta.selectionStart, ta.selectionEnd); }
  ta.oncopy = grab; ta.oncut = grab;
  function outside(e) { e.preventDefault(); var n = $('#wpn'); n.classList.add('pm-bad'); n.textContent = 'You cannot paste text from outside the test. Type your answer, as in the real test.'; }
  ta.onpaste = function (e) { var t = (e.clipboardData || window.clipboardData).getData('text'); if (!own || t.replace(/\s+/g, ' ').trim() !== own.replace(/\s+/g, ' ').trim()) outside(e); };
  /* dragging your own words inside the box is fine; text dragged in from outside is not */
  var drag = false; ta.ondragstart = function () { drag = true; }; ta.ondragend = function () { drag = false; };
  ta.ondrop = function (e) { if (!drag) outside(e); };
  upd();
  var done = false;
  function go(up) { if (done || me !== runId) return; done = true; stopTimer(); if (i < T.writing.length - 1) writingTask(i + 1, up ? 'Time is up for Task ' + (i + 1) + '. Your answer is saved.' : ''); else afterSection('W', up ? UP : ''); }
  $('#wnext').onclick = function () { if (confirm((wc(ta.value) ? '' : 'You have not written anything. ') + 'You cannot come back to this task. Continue?')) go(false); };
  startTimer('W' + i, w.mins * 60, function () { go(true); });
}
RUN.W = writing;

/* ---------- Speaking ---------- */
var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
var stream = null, ac = null, an = null, abuf = null;
function recLang() { var l = navigator.language || ''; return /^en-(CA|US|GB|IN|AU)$/i.test(l) ? l : 'en-IN'; }
function pickMime() { if (!window.MediaRecorder || !MediaRecorder.isTypeSupported) return ''; var c = ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4', 'audio/ogg;codecs=opus']; for (var i = 0; i < c.length; i++) if (MediaRecorder.isTypeSupported(c[i])) return c[i]; return ''; }
function getMic() {
  if (stream && stream.active !== false) return Promise.resolve(stream);
  releaseMic();
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) return Promise.reject(new Error('no mic'));
  return navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } }).then(function (s) {
    stream = s;
    try { ac = new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume(); an = ac.createAnalyser(); an.fftSize = 1024; ac.createMediaStreamSource(s).connect(an); abuf = new Float32Array(an.fftSize); } catch (e) { an = null; }
    return s;
  });
}
function rms() { if (!an) return 0; an.getFloatTimeDomainData(abuf); var sum = 0; for (var i = 0; i < abuf.length; i++) sum += abuf[i] * abuf[i]; return Math.sqrt(sum / abuf.length); }
var recOff = null;     /* stops a running recording when the student leaves */
function releaseMic() { if (recOff) recOff(); if (stream) stream.getTracks().forEach(function (t) { t.stop(); }); stream = null; try { ac && ac.close(); } catch (e) {} ac = an = null; }
function beep() { try { var c = ac || new (window.AudioContext || window.webkitAudioContext)(), o = c.createOscillator(), g = c.createGain(); o.frequency.value = 880; g.gain.value = 0.08; o.connect(g); g.connect(c.destination); o.start(); o.stop(c.currentTime + 0.25); if (c !== ac) o.onended = function () { c.close(); }; } catch (e) {} }
var skipCount = null;
function countdown(secs, el, bar, me) {
  return new Promise(function (res) {
    var left = secs, iv, over = false;
    function end() { if (over) return; over = true; clearInterval(iv); res(); }
    function draw() { el.textContent = mmss(left); if (bar) bar.style.width = Math.round((secs - left) / secs * 100) + '%'; }
    draw(); iv = setInterval(function () { if (me !== runId) { over = true; return clearInterval(iv); } left--; draw(); if (left <= 0) end(); }, 1000);
    skipCount = end;
  });
}
function speaking() {
  silenceAll(); S.sec = 'S'; save(); secEl.textContent = 'Speaking'; nav.classList.add('pm-hide'); stopTimer();
  var from = S.speak.length, early = document.createElement('div');
  if (from >= T.speaking.length) { afterSection('S'); return; }
  early.innerHTML = T.scene || '';   /* loads the picture for Tasks 3 and 4 in advance */
  screen('<div class="pm-card"><h2 class="pm-h">Speaking</h2>' + (from ? warn('You have finished ' + from + ' of ' + T.speaking.length + ' tasks. You continue with Task ' + (from + 1) + '. <button type="button" class="pm-link" id="s1">Start again from Task 1</button>') : '') + '<ul class="pm-list"><li>This practice test has <b>Tasks 1 to 4</b> of the real test\u2019s 8 Speaking tasks.</li><li>Each task has preparation time, then recording time. Recording starts automatically when preparation time ends, as in the real test.</li><li>Speak until the timer ends. In the real test you cannot stop early.</li></ul>' +
    '<p class="pm-warn"><b>Your recordings stay on this device.</b> They are not uploaded anywhere. You can play them back and share them at the end, but they are lost if you close or reload this page.</p>' +
    '<div class="pm-mic"><button class="pm-btn ghost" id="mt">Test my microphone</button><div class="pm-meter" aria-hidden="true"><i id="mlv"></i></div></div><p class="pm-note" id="mst" role="status">Allow microphone access when your browser asks.</p>' +
    '<div class="pm-row"><button class="pm-btn" id="ss">' + (from ? 'Continue' : 'Start') + ' Speaking</button><button type="button" class="pm-link" id="sback">Back to test menu</button></div></div>');
  var mv = null;
  $('#sback').onclick = home;
  if (from) $('#s1').onclick = function () { if (confirm('Start Speaking again from Task 1? Your earlier answers for it will be cleared.')) { redo('S'); speaking(); } };
  $('#mt').onclick = function () { getMic().then(function () { if (!$('#mst')) return; $('#mst').textContent = 'Say a few words. The bar should move when you speak.'; clearInterval(mv); mv = setInterval(function () { var b = $('#mlv'); if (!b) return clearInterval(mv); b.style.width = Math.min(100, Math.round(rms() * 900)) + '%'; }, 100); }, function () { if ($('#mst')) $('#mst').textContent = 'The microphone is blocked or not available. Allow it in your browser settings, or carry on and type your answers instead.'; }); };
  $('#ss').onclick = function () {
    this.disabled = true; $('#mst').textContent = 'Waiting for the microphone. Choose \u201cAllow\u201d if your browser asks.';
    clearInterval(mv); var me = ++runId;
    getMic().catch(function () { return null; }).then(function () { if (me === runId) runSpeaking(from, me); });
  };
}
/* the clock starts when the picture is on the screen */
function picture() {
  var im = $('.pm-scene-w img'), tried = 0;
  if (!im || (im.complete && im.naturalWidth)) return Promise.resolve();
  return new Promise(function (res) {
    var slow = setTimeout(res, 15000);
    im.onload = function () { clearTimeout(slow); res(); };
    im.onerror = function () {
      if (!tried++) { im.src = im.getAttribute('src') + '?again=1'; return; }
      clearTimeout(slow); if (im.parentNode) im.parentNode.innerHTML = '<p class="pm-warn">The picture did not load. Use this description of it: ' + esc(T.sceneText || '') + '</p>'; res();
    };
    if (im.complete) im.onerror();
  });
}
function runSpeaking(i, me) {
  if (me !== runId) return;
  var tasks = T.speaking;
  if (i >= tasks.length) { releaseMic(); afterSection('S'); return; }
  var t = tasks[i]; awake(true);
  secEl.textContent = 'Speaking \u00b7 Task ' + (i + 1) + ' of ' + tasks.length;
  screen('<div class="pm-card pm-spk"><p class="pm-eye">Speaking ' + t.title + '</p><p class="pm-sq">' + t.q + '</p>' + (t.scene ? '<div class="pm-scene-w">' + T.scene + '</div><button type="button" class="pm-link pm-zoom" id="szm" aria-pressed="false">Make the picture larger</button>' : '') +
    '<div class="pm-stage" id="stg"><div class="pm-st-h"><b id="stl">' + (t.scene ? 'Loading the picture\u2026' : 'Preparation time') + '</b><span class="pm-st-t" id="stt"></span></div><div class="pm-prog"><i id="stb"></i></div><p class="pm-note" id="stn">Plan what you will say. Recording starts automatically.</p></div>' +
    '<div id="sout"></div><div class="pm-row"><button type="button" class="pm-link" id="sstop">Stop and go to the menu</button></div></div>');
  if (t.scene) $('#szm').onclick = function () { var w = $('.pm-scene-w'), on = w.classList.toggle('big'); this.setAttribute('aria-pressed', String(on)); this.textContent = on ? 'Make the picture smaller' : 'Make the picture larger'; if (on) w.scrollLeft = (w.scrollWidth - w.clientWidth) / 2; };
  $('#sstop').onclick = function () { if (confirm(S.speak[i] ? 'Go to the menu? Your finished tasks are saved.' : 'Stop Speaking? Your finished tasks are saved. When you come back, this task starts again.')) leave(); };
  (t.scene ? picture() : Promise.resolve()).then(function () {
    if (me !== runId) return; $('#stl').textContent = 'Preparation time';
    return countdown(t.prep, $('#stt'), $('#stb'), me);
  }).then(function () { if (me === runId) return record(t, i, me); }).then(function (r) {
    if (!r || me !== runId) return;
    S.speak[i] = { id: t.id, title: t.title, q: t.q, a: r.text, typed: r.typed, m: r.m, secs: t.speak }; save();
    var last = i === tasks.length - 1, gone = false, hold = false;
    $('#stg').classList.remove('pm-live');
    $('#stg').innerHTML = '<p class="pm-done">\u2714 Task ' + (i + 1) + ' finished.' + (REC[i] ? ' Your recording is kept on this device until the end of the test.' : '') + '</p><p class="pm-note" id="sauto">' + (last ? 'Speaking ends' : 'Task ' + (i + 2) + ' starts') + ' in <b id="scd"></b>. <button type="button" class="pm-link" id="shold">Wait, I need a break</button></p><div class="pm-row"><button class="pm-btn" id="snx">' + (last ? 'Finish Speaking' : 'Continue to Task ' + (i + 2)) + '</button></div>';
    $('#sout').innerHTML = '';
    function on() { if (gone || me !== runId) return; gone = true; runSpeaking(i + 1, me); }
    /* the real test goes to the next task by itself */
    countdown(10, $('#scd'), null, me).then(function () { if (!hold) on(); });
    $('#shold').onclick = function () { hold = true; $('#sauto').textContent = 'Take your time. Press the button when you are ready.'; };
    $('#snx').onclick = on;
  });
}
/* the words of one recognition run. Chrome on Android sends the growing sentence as several results, so a result that repeats the one before it takes its place. */
function words(results) {
  var out = [];
  for (var k = 0; k < results.length; k++) {
    var w = results[k][0].transcript.trim(), last = out[out.length - 1];
    if (w && last && w.toLowerCase().indexOf(last.toLowerCase()) === 0) out[out.length - 1] = w; else if (w) out.push(w);
  }
  return out.join(' ');
}
function record(t, i, me) {
  return new Promise(function (res) {
    var chunks = [], mr = null, recog = null, txt = '', before = '', quick = 0, ended = false, recStopped = true, typedBox = null, heardAll = null;
    var speakMs = 0, startedV = false, silent = 0, pauses = 0, longest = 0, floor = null, first = 0, lastV = 0, t0 = Date.now(), meter;
    $('#stl').textContent = 'Recording'; $('#stg').classList.add('pm-live'); $('#stn').innerHTML = '<span class="dot"></span> Speak now. Recording ends when the timer reaches zero. <button type="button" class="pm-link" id="sfin">Finish early</button>';
    beep();
    if (stream && window.MediaRecorder) {
      try {
        var mime = pickMime(); mr = mime ? new MediaRecorder(stream, { mimeType: mime }) : new MediaRecorder(stream);
        mr.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); };
        mr.onstop = function () { if (chunks.length && me === runId) { var b = new Blob(chunks, { type: mr.mimeType || mime || 'audio/webm' }); REC[i] = { blob: b, url: URL.createObjectURL(b), type: b.type, title: t.title }; } recStopped = true; maybeDone(); };
        mr.start(1000); recStopped = false;
      } catch (e) { mr = null; recStopped = true; }
    }
    if (an) meter = setInterval(function () {
      var v = rms(); if (floor === null || v < floor) floor = v; else floor += (v - floor) * 0.004;
      if (v > Math.max(0.012, floor * 3)) { speakMs += 100; if (!first) first = Date.now(); if (startedV && silent >= 1500) { pauses++; longest = Math.max(longest, silent); } silent = 0; startedV = true; lastV = Date.now(); }
      else if (startedV) silent += 100;
    }, 100);
    recOff = function () { recOff = null; ended = true; clearInterval(meter); try { if (recog) recog.stop(); } catch (e) {} try { if (mr && mr.state !== 'inactive') mr.stop(); } catch (e) {} };
    var out = $('#sout');
    /* no live text: the student types the answer, so there is always something to mark */
    function typing(why) {
      if (typedBox || me !== runId || !out) return; recog = null;
      out.innerHTML = '<label class="pm-note" for="styp">' + why + '</label><textarea class="pm-ta pm-ta-s" id="styp" lang="en-CA" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false"></textarea>';
      typedBox = $('#styp'); typedBox.value = txt;
    }
    if (Rec && stream) {
      out.innerHTML = '<div class="pm-tr" id="stx">(Your words will appear here as you speak.)</div>';
      try {
        var born = 0, dead = 'Your browser stopped turning speech into text. ' + (mr ? 'You are still being recorded. ' : '') + 'Type what you say so that it can be marked:';
        recog = new Rec(); recog.lang = recLang(); recog.continuous = true; recog.interimResults = true;
        recog.onresult = function (e) { if (typedBox) return; born = 0; txt = (before + ' ' + words(e.results)).trim(); var el = $('#stx'); if (el) el.textContent = txt; };
        recog.onerror = function (e) { if (!ended && /^(network|not-allowed|service-not-allowed|audio-capture|language-not-supported)$/.test(e.error)) typing(dead); };
        recog.onend = function () {
          before = txt; if (ended) { if (heardAll) heardAll(); return; }
          if (me !== runId || typedBox) return;
          quick = Date.now() - born < 1000 ? quick + 1 : 0; if (quick > 4) return typing(dead);
          setTimeout(function () { if (!ended && !typedBox) try { born = Date.now(); recog.start(); } catch (e) {} }, 200);
        };
        born = Date.now(); recog.start();
      } catch (e) { recog = null; }
    }
    if (!recog && !typedBox) typing((stream ? 'Live transcription needs Google Chrome. ' : 'No microphone, so nothing is being recorded. ') + 'Type what you said (or would say) so that it can be marked:');
    var cd = countdown(t.speak, $('#stt'), $('#stb'), me);
    $('#sfin').onclick = function () { if (confirm('Finish this recording now? In the real test the recording runs until the timer ends.') && !ended && skipCount) skipCount(); };
    var finished = false, wantTyped = false;
    function finish(typed) { wantTyped = typed; finished = true; maybeDone(); }
    function maybeDone() {
      if (!finished || !recStopped) return; finished = false;
      var m = an ? { speak: Math.round(speakMs / 1000), span: first ? Math.round(((lastV || Date.now()) - first) / 1000) : 0, pauses: pauses, longest: Math.round(longest / 100) / 10, start: first ? Math.round((first - t0) / 100) / 10 : null } : null;
      res({ text: (wantTyped && typedBox ? typedBox.value : txt).trim(), typed: !!wantTyped, m: m });
    }
    function lastWords(msg) {
      $('#stg').innerHTML = '<p class="pm-done">' + msg + '</p><div class="pm-row"><button class="pm-btn" id="stc">Save my answer</button></div>';
      $('#stc').onclick = function () { this.disabled = true; typedBox.readOnly = true; finish(true); };
    }
    cd.then(function () {
      ended = true; clearInterval(meter); recOff = null;
      var wasOn = recog && !typedBox, settled = false;
      try { if (recog) recog.stop(); } catch (e) {}
      try { if (mr && mr.state !== 'inactive') mr.stop(); else recStopped = true; } catch (e) { recStopped = true; }
      setTimeout(function () { recStopped = true; maybeDone(); }, 4000);   /* never hang if a browser does not fire onstop */
      if (me !== runId) return;
      $('#stg').classList.remove('pm-live');
      if (!wasOn) return lastWords('Time is up. Finish typing, then continue.');
      $('#stg').innerHTML = '<p class="pm-note">Saving your answer\u2026</p>';
      function settle() {
        if (settled || me !== runId) return; settled = true;
        if (txt) return finish(false);
        typing('We could not turn your speech into text. Type what you said so that it can be marked, or leave this empty:'); lastWords('Time is up.' + (chunks.length ? ' Your voice is recorded.' : ''));
      }
      heardAll = function () { setTimeout(settle, 100); }; setTimeout(settle, 1500);   /* the last words arrive a moment after the end */
    });
  });
}
RUN.S = speaking;

/* ---------- AI marking ---------- */
/* each answer is marked once: the result is kept with a fingerprint of the answer, so opening the results page again does not send it a second time */
var AI = {};
function print(t) { var h = 5381; for (var i = 0; i < t.length; i++) h = (h * 33 ^ t.charCodeAt(i)) >>> 0; return h.toString(36) + t.length; }
function aiScore(kind, prompt, text) {
  var id = kind + print(text), kept = S.ai[kind];
  if (kept && kept.id === id) return Promise.resolve(kept.r);
  if (!AI[id]) AI[id] = askAI(kind, prompt, text).then(function (r) { if (!r || typeof r.level !== 'number' || !r.criteria) throw new Error('no level'); S.ai[kind] = { id: id, r: r }; save(); delete AI[id]; return r; }).catch(function (e) { delete AI[id]; throw e; });
  return AI[id];
}
function askAI(kind, prompt, text) {
  return fetch('/api/celpip-score', { method: 'POST', headers: { 'Content-Type': 'application/json', 'x-pe-key': window.PE_KEY || '' }, body: JSON.stringify({ kind: kind, test: T.id, prompt: plain(prompt), text: text, metrics: '' }) })
    .then(function (r) { if (!r.ok) throw new Error('score ' + r.status); return r.json(); });
}
function speakSummary() {
  return S.speak.filter(Boolean).map(function (x) {
    var m = x.m;
    return x.title + ' (' + x.secs + ' seconds to speak)\nPrompt: ' + x.q + '\nTranscript' + (x.typed ? ' (typed by the candidate)' : ' (speech recognition)') + ': ' + (x.a || '(nothing was captured)') +
      (m ? '\n[Measured from the recording: voice detected for ' + m.speak + 's; started speaking after ' + (m.start == null ? '-' : m.start + 's') + '; pauses over 1.5s: ' + m.pauses + '; longest pause ' + m.longest + 's]' : '');
  }).join('\n\n');
}

/* ---------- Results ---------- */
var SKILLS = {
  gist: ['Main idea', 'Before you look at the options, say in one sentence what the recording or text is mainly about. Main-idea questions reward the big picture, not a single word you heard.'],
  detail: ['Specific details', 'Track numbers, days, places and changes of plan (\u201cit was going to be\u2026 but now\u2026\u201d). Wrong options often reuse words from the recording in the wrong way.'],
  infer: ['Reasons and what will happen next', 'After each key line, ask why the speaker said it and what they will do next. The answer is usually said in different words from the option.'],
  attitude: ['Opinions and attitudes', 'Note who holds each opinion. Wrong options often give one person\u2019s view to someone else.'],
  cloze: ['Completing a response (drop-down blanks)', 'Read the whole response first, then match each blank to the part of the original text it answers. The choice must also fit the grammar of the sentence.'],
  diagram: ['Using information in a diagram', 'Scan the diagram\u2019s headings (ages, times, prices) before you read the email, and do the arithmetic on paper: price blanks often need two numbers added or multiplied.'],
  locate: ['Matching statements to paragraphs', 'Sum up each paragraph in three or four words before reading the statements. Statements paraphrase the text, so match meaning, not words.'],
  notgiven: ['Spotting information that is not given (E)', 'Choose E only when no paragraph says it. A paragraph can mention the topic without making the claim in the statement.']
};
function lowest(arr) { var lo = null; arr.forEach(function (x) { Object.keys(x.criteria || {}).forEach(function (k) { if (!lo || x.criteria[k] < lo[1]) lo = [k, x.criteria[k]]; }); }); return lo ? lo[0] + ' (' + lvTxt(lo[1]) + ')' : '-'; }
function cut(s, n) { s = String(s || ''); return s.length > n ? s.slice(0, n).replace(/[\ud800-\udbff]$/, '') + '\u2026' : s; }
function results(msg) {
  stopTimer(); silenceAll(); releaseMic(); awake(false); nav.classList.add('pm-hide'); secEl.textContent = 'Your results';
  var li = lItems(), ri = rItems();
  function markAll(items, store) { var c = 0; items.forEach(function (x) { x.given = store[x.it.n] || ''; x.ok = x.given === x.it.a; if (x.ok) c++; }); return c; }
  var lc = markAll(li, S.ans.L), rc = markAll(ri, S.ans.R);
  var Lv = S.done.L ? levelFrom(lc, li.length, L_TAB) : null, Rv = S.done.R ? levelFrom(rc, ri.length, R_TAB) : null;
  S.results.L = Lv; S.results.R = Rv; S.results.Lc = lc; S.results.Rc = rc; S.results.W = S.results.S = null; save();

  /* breakdown by question type */
  var rows = [];
  [['Listening', li, S.done.L], ['Reading', ri, S.done.R]].forEach(function (z) {
    if (!z[2]) return; var by = {};
    z[1].forEach(function (x) { var k = x.it.skill; by[k] = by[k] || { c: 0, t: 0 }; by[k].t++; if (x.ok) by[k].c++; });
    Object.keys(by).forEach(function (k) { rows.push({ sec: z[0], k: k, c: by[k].c, t: by[k].t, lost: by[k].t - by[k].c }); });
  });
  rows.sort(function (a, b) { return b.lost - a.lost || a.c / a.t - b.c / b.t; });
  var weak = rows.filter(function (r) { return r.lost > 0; }).slice(0, 3);
  var brk = rows.length ? '<div class="pm-fb"><h3>Where you lost marks</h3><table class="pm-tbl pm-brk"><tr><th>Question type</th><th>Score</th><th>Lost</th></tr>' + rows.map(function (r) {
      return '<tr><td><b>' + SKILLS[r.k][0] + '</b><br><span class="pm-note">' + r.sec + '</span></td><td><span class="pm-bar"><i style="width:' + Math.round(r.c / r.t * 100) + '%"></i></span>' + r.c + '/' + r.t + '</td><td class="' + (r.lost ? 'no' : 'ok') + '">' + r.lost + '</td></tr>'; }).join('') + '</table>' +
    '<h3 style="margin-top:16px">What to practise next</h3>' + (weak.length ? '<ol class="pm-list">' + weak.map(function (r) { return '<li><b>' + SKILLS[r.k][0] + ' (' + r.sec + ').</b> ' + SKILLS[r.k][1] + '</li>'; }).join('') + '</ol>' : '<p>You lost no marks in the sections you took. Try a harder target: finish each Reading part with two minutes to spare.</p>') + '<div id="wsnext"></div></div>' : '<div id="wsnext"></div>';

  function review(items, title, total) {
    var h = '<details class="pm-fb"><summary><b>' + title + ': every answer explained</b> (' + total + ')</summary>', cur = null;
    items.forEach(function (x) {
      if (x.part !== cur) { cur = x.part; h += '<h4 class="pm-rvh">' + x.part.title + '</h4>'; }
      h += '<div class="pm-rv ' + (x.ok ? 'is-ok' : 'is-no') + '"><p><span class="qn">' + x.it.n + '</span>' + (x.it.q || 'Blank ' + x.it.n) + ' <b class="' + (x.ok ? 'ok">\u2713' : 'no">\u2717') + '</b></p>' +
        '<p class="pm-ans">Your answer: <b>' + (x.given ? esc(optText(x, x.given)) : 'no answer') + '</b>' + (x.ok ? '' : ' \u00b7 Correct: <b>' + esc(optText(x, x.it.a)) + '</b>') + '</p><p class="pm-why">' + esc(x.it.why) + '</p></div>';
    });
    return h + '</details>';
  }
  function transcripts() {
    return '<details class="pm-fb"><summary><b>Listening transcripts</b></summary>' + T.listening.parts.map(function (p) {
      return '<h4 class="pm-rvh">' + p.title + '</h4>' + p.sections.map(function (s, si) { return (p.sections.length > 1 ? '<p class="pm-note"><b>Section ' + (si + 1) + '</b></p>' : '') + (T.audio ? '<audio controls preload="none" src="' + T.audio + s.clip + '.mp3"></audio>' : '') + '<div class="pm-tx">' + s.script.map(function (l) { return '<p><b>' + esc((p.speakers[l[0]] || {}).name || l[0]) + ':</b> ' + esc(l[1]) + '</p>'; }).join('') + '</div>'; }).join('');
    }).join('') + '</details>';
  }
  function card(id, label, v, sub) {
    return '<div class="pm-band"><b id="' + id + '">' + (v === undefined ? '\u2026' : lvTxt(v)) + '</b><span>' + label + '<br>' + sub + '</span><small id="' + id + 'c">' + (v != null ? clbTxt(v) : '') + '</small></div>';
  }
  var recs = REC.filter(Boolean), wait4 = [S.done.W ? 'Writing' : '', S.done.S ? 'Speaking' : ''].filter(Boolean).join(' and ');
  var root = screen('<div class="pm-res"><div class="pm-card" style="max-width:none">' + warn(typeof msg === 'string' ? msg : '') + '<h2 class="pm-h">Your estimated CELPIP levels</h2><p>' + esc(user.name) + ' \u00b7 ' + esc(T.title) + '</p>' +
    '<div class="pm-bands">' +
      card('bl', 'Listening', S.done.L ? Lv : null, S.done.L ? lc + '/' + li.length + ' correct' : 'Not taken') +
      card('br', 'Reading', S.done.R ? Rv : null, S.done.R ? rc + '/' + ri.length + ' correct' : 'Not taken') +
      card('bw', 'Writing', S.done.W ? undefined : null, S.done.W ? 'AI estimate' : 'Not taken') +
      card('bs', 'Speaking', S.done.S ? undefined : null, S.done.S ? 'AI estimate' : 'Not taken') +
      '<div class="pm-band all"><b id="bo">\u2026</b><span>Lowest skill</span><small id="boc"></small></div></div>' +
    '<p class="pm-note">CELPIP levels match CLB levels (CELPIP 7 = CLB 7). For Canada PR, each skill must meet the minimum on its own, so your lowest skill matters most. These are <b>estimates from a shorter practice test, not official CELPIP scores</b>: Listening is estimated from 24 questions instead of 38, both Listening and Reading use the approximate conversion chart that CELPIP publishes, and Writing and Speaking are estimated by AI against the four CELPIP rating areas. Listening Parts 5 and 6 are not included, so your real Listening level may be different. M means minimal: below level 3.</p>' +
    '<div class="pm-row"><a class="pm-btn green pm-hide" id="wa" href="https://wa.me/919877714284" target="_blank" rel="noopener">Send my answers to PrepEve on WhatsApp</a><button class="pm-btn ghost pm-hide" id="copy">Copy all my answers</button><button class="pm-btn ghost" id="again">Back to test menu</button></div>' +
    '<p class="pm-note" id="cpn" role="status">' + (wait4 ? 'Marking your ' + wait4 + '. This can take up to a minute.' : '') + '</p>' +
    '<p class="pm-note pm-hide" id="wan">This opens WhatsApp with your levels, your Writing and your Speaking transcripts ready to send. Nothing is sent until you press send in WhatsApp. If you also want a trainer to hear your Speaking, share your recordings in the same chat.</p></div>' +
    (S.done.S ? '<div class="pm-fb" id="recs"><h3>Your Speaking recordings</h3>' + (recs.length ? '<p class="pm-warn">These recordings are only on this device. They have not been uploaded or sent to anyone, and they will be lost when you close or reload this page. Save or share them now if you want to keep them.</p>' +
      REC.map(function (r, k) { return r ? '<div class="pm-recrow"><b>' + esc(r.title) + '</b><audio controls preload="metadata" src="' + r.url + '"></audio>' + (S.speak[k] && S.speak[k].a ? '<p class="pm-note">Transcript: ' + esc(S.speak[k].a) + '</p>' : '') + '</div>' : ''; }).join('') +
      '<div class="pm-row"><button class="pm-btn" id="shr">Share my recordings</button></div><div id="dls" class="pm-dls"></div>'
      : '<p class="pm-note">' + (S.speak.length ? 'No recordings are available. They are kept only until this page is closed or reloaded, and none are made if the microphone was not available.' : 'No answers recorded.') + '</p>') + '</div>' : '') +
    '<div id="wfb"></div><div id="sfb"></div>' + brk +
    (S.done.L ? review(li, 'Listening', lc + '/' + li.length) + transcripts() : '') +
    (S.done.R ? review(ri, 'Reading', rc + '/' + ri.length) : '') + '</div>');
  var me = runId;
  $('#again').onclick = home;

  /* recordings: share or download */
  var shr = $('#shr');
  if (shr) shr.onclick = function () {
    function dls() { $('#dls').innerHTML = '<p class="pm-note">Download each recording, then attach it in WhatsApp:</p>' + files.map(function (f) { return '<a class="pm-btn ghost pm-sm" download="' + f.name + '" href="' + URL.createObjectURL(f) + '">Download ' + esc(f.name) + '</a>'; }).join(''); }
    var files = []; REC.forEach(function (r, k) { if (!r) return; var ext = /mp4/.test(r.type) ? 'm4a' : /ogg/.test(r.type) ? 'ogg' : 'webm'; files.push(new File([r.blob], 'celpip-practice-speaking-task' + (k + 1) + '.' + ext, { type: r.type.split(';')[0] })); });
    if (navigator.canShare && navigator.canShare({ files: files })) {
      navigator.share({ files: files, title: 'My CELPIP practice Speaking recordings', text: 'My Speaking recordings from the PrepEve CELPIP practice test.' }).catch(function (e) { if (e.name !== 'AbortError') dls(); });
    } else dls();
  };

  /* AI marking for Writing and Speaking */
  function crit(o) { return '<div class="pm-crit">' + Object.keys(o.criteria).map(function (k) { return '<span>' + esc(k) + '</span><b>' + lvTxt(o.criteria[k]) + '</b>'; }).join('') + '</div><ul>' + (o.feedback || []).map(function (f) { return '<li>' + esc(f) + '</li>'; }).join('') + '</ul>'; }
  function fill(id, html) { if (me === runId && $(id, root)) $(id, root).innerHTML = html; }
  function fail(id, what) { fill(id, '<div class="pm-fb"><h3>' + what + ' was not marked</h3><p>Automatic marking is not available right now. Your answers are saved on this device. Try again in a few minutes, or send your answers on WhatsApp.</p><button type="button" class="pm-btn ghost pm-sm" data-retry>Try marking again</button></div>'); }
  root.addEventListener('click', function (e) { if (e.target.hasAttribute('data-retry')) results(); });
  var W = T.writing, wR = null, sR = null, mine = JSON.stringify([S.writing, S.speak]);
  function same() { return mine === JSON.stringify([S.writing, S.speak]); }   /* false when the student has started one of these sections again */
  var hasW = S.done.W && W.some(function (w) { return wc(S.writing[w.id]) > 0; });
  var wP = !S.done.W ? Promise.resolve() : !hasW ? Promise.resolve().then(function () { S.results.W = 0; fill('#wfb', '<div class="pm-fb"><h3>Writing</h3><p>Nothing was written, so this is reported as M (minimal).</p></div>'); }) :
    Promise.all(W.map(function (w) { return aiScore(w.id === 'W1' ? 'writing_email' : 'writing_survey', w.prompt, S.writing[w.id] || ''); }))
    .then(function (a) { if (!same()) return; wR = a; S.results.W = Math.round(a.reduce(function (s, x) { return s + x.level; }, 0) / a.length);
      fill('#wfb', a.map(function (x, k) { return '<div class="pm-fb"><h3>Writing ' + W[k].title + ': level ' + lvTxt(x.level) + '</h3>' + crit(x) + '</div>'; }).join('')); })
    .catch(function () { fail('#wfb', 'Writing'); });
  var hasS = S.done.S && S.speak.some(function (x) { return x && wc(x.a) > 0; });
  var sP = !S.done.S ? Promise.resolve() : !hasS ? Promise.resolve().then(function () { S.results.S = 0; fill('#sfb', '<div class="pm-fb"><h3>Speaking</h3><p>No words were captured, so this is reported as M (minimal). Use Google Chrome for live transcription, or type your answers when asked.</p></div>'); }) :
    aiScore('speaking', 'CELPIP-General Speaking Tasks 1 to 4' + (T.sceneText ? '\n\nWhat the picture for Tasks 3 and 4 shows (use this to judge whether the description and predictions fit the picture): ' + T.sceneText : ''), speakSummary())
    .then(function (a) { if (!same()) return; sR = a; S.results.S = a.level;
      fill('#sfb', '<div class="pm-fb"><h3>Speaking: level ' + lvTxt(a.level) + '</h3>' + crit(a) + '<p class="pm-note">This estimate is made from the transcript and the timing of your recordings. It cannot fully judge pronunciation or tone, which count towards Listenability in the real test.</p></div>'); })
    .catch(function () { fail('#sfb', 'Speaking'); });
  Promise.all([wP, sP]).then(function () {
    if (!same()) return; save();
    function lv(k) { return S.done[k] && S.results[k] != null ? lvTxt(S.results[k]) : '-'; }
    var sum = 'CELPIP practice ' + T.id + ': L ' + lv('L') + (S.done.L ? ' (' + lc + '/' + li.length + ')' : '') + ', R ' + lv('R') + (S.done.R ? ' (' + rc + '/' + ri.length + ')' : '') + ', W ' + lv('W') + ', S ' + lv('S');
    if (S.results.sent !== sum) { track('done', sum); S.results.sent = sum; save(); }
    if (me !== runId) return;   /* the student has left the results page */
    function put(id, v, done) { if (!done) return; $('#' + id).textContent = lvTxt(v); $('#' + id + 'c').textContent = v == null ? 'Not marked' : clbTxt(v); }
    put('bw', S.results.W, S.done.W); put('bs', S.results.S, S.done.S);
    var vals = ['L', 'R', 'W', 'S'].map(function (k) { return S.done[k] ? S.results[k] : undefined; });
    var all = vals.every(function (v) { return v != null; });
    var low = all ? Math.min.apply(null, vals) : null;
    $('#bo').textContent = all ? lvTxt(low) : '\u2014'; $('#boc').textContent = all ? clbTxt(low) : (Object.keys(S.done).length < 4 ? 'Full test only' : 'Needs all four');
    var ws = []; if (wR) ws.push('Writing: ' + lowest(wR)); if (sR) ws.push('Speaking: ' + lowest([sR]));
    if (ws.length) fill('#wsnext', '<p><b>Writing and Speaking.</b> Your lowest rating area: ' + ws.join(' \u00b7 ') + '. The feedback points above say what to change.</p>');
    function text(w, s) {
      var m = 'Hi PrepEve! I ' + (Object.keys(S.done).length < 4 ? 'practised part of ' : 'took ') + 'the ' + T.title + ' (estimated levels, not official).\n' + sum;
      if (S.done.W) W.forEach(function (x) { if (S.writing[x.id]) m += '\n\nWriting ' + x.title + ':\n' + cut(S.writing[x.id], w); });
      if (S.done.S) S.speak.forEach(function (x) { if (x) m += '\n\nSpeaking ' + x.title + ' (transcript' + (x.typed ? ', typed' : '') + '):\n' + (cut(x.a, s) || '(nothing captured)'); });
      return m + (recs.length ? '\n\nI will share my Speaking recordings in this chat.' : '');
    }
    var full = text(1e5, 1e5), short = full.length <= 3500 ? full : text(900, 300) + '\n\n(Shortened. I can paste my full answers.)';
    $('#cpn').textContent = ''; ['#wa', '#copy', '#wan'].forEach(function (x) { $(x).classList.remove('pm-hide'); });
    $('#copy').onclick = function () { function no() { $('#cpn').textContent = 'Your browser blocked copying.'; } try { navigator.clipboard.writeText(full).then(function () { $('#cpn').textContent = 'Copied. Paste it into WhatsApp or an email.'; }, no); } catch (e) { no(); } };
    /* the answers go into the link only when it is tapped, so analytics never sees them */
    $('#wa').onclick = function (e) { e.preventDefault(); window.open(WA + encodeURIComponent(short), '_blank', 'noopener'); };
  });
}

/* ---------- lead tracking: off while private ---------- */
function track(stage, sum) {
  if (PRIV) return;
  if (typeof window.gtag === 'function') window.gtag('event', stage === 'start' ? 'mock_test_start' : 'mock_test_complete', { test_id: T.id });
  /* the sign-up page has already saved the lead, so only the result adds a row */
  if (stage === 'start' || !user.phone) return;
  var url = SHEET + '?name=' + encodeURIComponent(user.name) + '&phone=' + encodeURIComponent(user.phone) + '&band=' + encodeURIComponent(sum) + '&source=' + encodeURIComponent('celpip-mock-test-' + NUM) + '&t=' + Date.now();
  try { fetch(url, { method: 'GET', mode: 'no-cors', keepalive: true }).catch(function () {}); } catch (e) {}
}

window.addEventListener('beforeunload', function (e) { if ((S.sec && !S.done[S.sec]) || REC.some(Boolean)) { e.preventDefault(); e.returnValue = ''; } });
window.addEventListener('pagehide', function () { if (S.sec) save(); });
if (S.sec === 'R' && !S.done.R) reading(); else if (S.sec === 'W' && !S.done.W) writing(); else home(begun(S.sec) ? 'Your answers are saved. Press Continue to go on from where you stopped.' : '');
});
