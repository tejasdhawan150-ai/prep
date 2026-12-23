/* PrepEve CELPIP practice test engine.
   Data comes from window.PE_TEST (see test1.js). Runs after the private access gate when /assets/mock/gate.js is loaded. */
(window.PE_GATE || Promise.resolve()).then(function boot() {
'use strict';
var PRIV = !!window.PE_PRIVATE, HUB = PRIV ? '/practice-room' : '/celpip-mock-test';
var T = window.PE_TEST, $ = function (s, r) { return (r || document).querySelector(s); };
var SHEET = 'https://script.google.com/macros/s/AKfycbxV6D1QlPWjlPg7QNH4RBQb3PoyisOElpEaKW_mbFkVkyeBfIJKPi7eiGfO42jUSTYLzg/exec';
var WA = 'https://wa.me/919877714284?text=';
var KEY = 'pe_' + String(T.id).replace(/-/g, '_');
/* Launch-time gate (name + WhatsApp, set on the landing page). Skipped while the test is private. */
var user = {}; try { user = JSON.parse(localStorage.getItem('pe_mock_user') || '{}'); } catch (e) {}
if (PRIV) user = { name: 'Tester', phone: '' };
if (!user.name) { location.href = HUB + '?need=1'; return; }

var BLANK = { sec: '', ans: { L: {}, R: {} }, writing: {}, speak: [], done: {}, left: {}, rp: 0, wp: 0, results: {} };
var S = JSON.parse(JSON.stringify(BLANK));
try { var saved = JSON.parse(localStorage.getItem(KEY) || 'null'); if (saved && saved.ans) S = saved; } catch (e) {}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
var REC = [];          /* speaking recordings: kept in memory only, never uploaded */
var runId = 0;         /* every section run gets a token; an old loop or timer stops as soon as the token changes */

var main = $('#pm-main'), nav = $('#pm-nav'), timerEl = $('#pm-timer'), secEl = $('#pm-sec');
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

/* ---------- level tables (approximate, on a 38-question scale) ---------- */
var L_TAB = [[35, 10], [33, 9], [28, 8], [22, 7], [17, 6], [11, 5], [7, 4], [4, 3]];
var R_TAB = [[33, 10], [31, 9], [27, 8], [22, 7], [17, 6], [11, 5], [8, 4], [5, 3]];
function levelFrom(raw, total, tab) { var eq = Math.round(raw / total * 38); for (var i = 0; i < tab.length; i++) if (eq >= tab[i][0]) return tab[i][1]; return 0; }
function lvTxt(v) { return v == null ? '\u2014' : v === 0 ? 'M' : v >= 10 ? '10+' : String(v); }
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
  nav.innerHTML = '<div class="pm-nums">' + nums.map(function (n) { return '<button type="button" data-go="' + n + '" class="' + (store[n] ? 'ans' : '') + '">' + n + '</button>'; }).join('') + '</div>';
  nav.classList.remove('pm-hide');
}
nav.addEventListener('click', function (e) {
  var n = e.target.getAttribute('data-go'); if (!n) return;
  var el = document.querySelector('#pm-scr [data-q="' + n + '"]'); if (el) { el.scrollIntoView({ block: 'center', behavior: 'smooth' }); setTimeout(function () { el.focus(); }, 300); }
});

/* ---------- audio: recorded file if present, otherwise browser speech ---------- */
var synth = window.speechSynthesis, voices = [], stopAudio = false;
function loadVoices() { voices = synth ? synth.getVoices() : []; }
if (synth) { loadVoices(); if (synth.addEventListener) synth.addEventListener('voiceschanged', loadVoices); else synth.onvoiceschanged = loadVoices; }
var FEM = /female|samantha|victoria|karen|moira|tessa|zira|aria|jenny|michelle|emma|ava|allison|susan|serena|libby|sonia|hazel|fiona|kate|linda|heather|joanna|salli|kimberly|ivy|clara|sara|veena|google us english/i;
var MAL = /(^|[^e])male|daniel|alex\b|fred|david|mark|guy|ryan|george|arthur|oliver|thomas|aaron|eric|christopher|andrew|brian|james|liam|matthew|justin|joey|rishi|ravi/i;
function pickVoice(g, idx) {
  var rank = function (v) { return /^en[-_]CA/i.test(v.lang) ? 0 : /^en[-_]US/i.test(v.lang) ? 1 : /^en[-_](GB|AU|IE|NZ)/i.test(v.lang) ? 2 : /^en/i.test(v.lang) ? 3 : 9; };
  var en = voices.filter(function (v) { return rank(v) < 9; }).sort(function (a, b) { return rank(a) - rank(b); });
  var pool = en.filter(function (v) { return g === 'F' ? FEM.test(v.name) && !/\bmale/i.test(v.name.replace(/female/i, '')) : MAL.test(v.name) && !/female/i.test(v.name); });
  if (!pool.length) pool = en;
  return pool.length ? pool[idx % pool.length] : null;
}
function aliveFn(me) { return function () { return !stopAudio && me === runId; }; }
function say(text, g, idx, alive) {
  alive = alive || function () { return !stopAudio; };
  return new Promise(function (res) {
    if (!synth) return res();
    var parts = String(text).match(/[^.!?…]+[.!?…]*[”"]?\s*/g) || [text], i = 0;
    (function next() {
      if (!alive() || i >= parts.length) return res();
      var u = new SpeechSynthesisUtterance(parts[i++].trim()), vo = pickVoice(g, idx || 0);
      if (vo) u.voice = vo; u.lang = vo ? vo.lang : 'en-CA'; u.rate = 0.97;
      u.pitch = g === 'F' ? 1.08 + 0.08 * (idx || 0) : 0.88 - 0.08 * (idx || 0);
      var done = false, guard = setTimeout(fin, 15000 + parts[i - 1].length * 120);
      function fin() { if (done) return; done = true; clearTimeout(guard); next(); }
      u.onend = u.onerror = fin; synth.speak(u);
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
    var done = false;
    function clear() { player.ontimeupdate = player.onended = player.onerror = null; }
    function fallback() { if (done) return; done = true; clear(); speakLines(script, speakers, onProg, alive).then(res); }
    player.ontimeupdate = function () { if (!alive()) { done = true; clear(); player.pause(); return res(); } if (player.duration && onProg) onProg(player.currentTime / player.duration); };
    player.onended = function () { if (done) return; done = true; clear(); if (onProg) onProg(1); res(); };
    player.onerror = fallback;
    player.src = T.audio + clip + '.mp3';
    var p = player.play(); if (p) p.catch(fallback);
  });
}
function narrate(text, alive) { return T.audio ? Promise.resolve() : say(text, T.listening.narrator.g, 1, alive); }

/* ---------- home ---------- */
var SECS = [['L', 'Listening', 'Parts 1\u20134 of 6 \u00b7 24 questions \u00b7 about 25 min'], ['R', 'Reading', 'All 4 parts \u00b7 38 questions \u00b7 43 min'], ['W', 'Writing', 'Both tasks \u00b7 27 + 26 min'], ['S', 'Speaking', 'Tasks 1\u20134 of 8 \u00b7 about 8 min']];
var RUN = {};
function redo(k) {
  delete S.done[k]; delete S.results[k]; S.results.sent = 0;
  Object.keys(S.left).forEach(function (x) { if (x.charAt(0) === k) delete S.left[x]; });
  if (k === 'L') S.ans.L = {};
  if (k === 'R') { S.ans.R = {}; S.rp = 0; }
  if (k === 'W') { S.writing = {}; S.wp = 0; delete S.results.wfb; }
  if (k === 'S') { S.speak = []; REC = []; delete S.results.sfb; }
  save();
}
function home() {
  stopTimer(); silenceAll(); nav.classList.add('pm-hide'); secEl.textContent = T.title;
  var next = SECS.filter(function (s) { return !S.done[s[0]]; })[0], any = Object.keys(S.done).length;
  screen('<div class="pm-card"><h2 class="pm-h">' + esc(T.title) + '</h2>' +
    '<p>This practice test follows the computer-delivered <b>CELPIP-General</b> test: the same task types, the same timers and the same order. Questions appear the way they do in the real test, and you cannot go back to a part once you leave it.</p>' +
    '<p class="pm-warn"><b>It is shorter than the real test.</b> It has Listening Parts 1\u20134 (24 of the real 38 questions), all 4 Reading parts, both Writing tasks and Speaking Tasks 1\u20134 (4 of the real 8). It takes about 2 hours 10 minutes; the real test takes about 3 hours.</p>' +
    '<div class="pm-choice pm-secs">' + SECS.map(function (s) { var d = S.done[s[0]]; return '<div class="pm-sec"><span class="pm-sec-i" aria-hidden="true">' + (d ? '\u2705' : '\u25cb') + '</span><span class="pm-sec-t"><b>' + s[1] + '</b><br><span class="pm-note">' + s[2] + '</span></span><button type="button" class="pm-btn ' + (d ? 'ghost' : '') + ' pm-sm" data-sec="' + s[0] + '">' + (d ? 'Redo' : 'Practise') + '</button></div>'; }).join('') + '</div>' +
    '<div class="pm-row">' + (next ? '<button class="pm-btn" id="go">' + (any ? 'Continue full test: ' : 'Start full test: ') + next[1] + '</button>' : '') +
    (any ? '<button class="pm-btn ' + (next ? 'ghost' : '') + '" id="res">See my results</button><button class="pm-btn ghost" id="reset">Start again</button>' : '') + '</div>' +
    '<p class="pm-note" style="margin-top:16px">Listening needs your speakers and Speaking needs your microphone. Google Chrome on a laptop or an Android phone works best. Your answers are saved in this browser until you finish.</p></div>');
  function begin(k) { if (!Object.keys(S.done).length && !S.sec) track('start'); if (S.sec === k && (k === 'L' || k === 'S')) redo(k); RUN[k](); }
  [].forEach.call(document.querySelectorAll('[data-sec]'), function (b) { b.onclick = function () {
    var k = b.getAttribute('data-sec');
    if (S.done[k]) { if (!confirm('Redo ' + b.closest('.pm-sec').querySelector('b').textContent + '? Your earlier answers for it will be cleared.')) return; redo(k); }
    begin(k);
  }; });
  var go = $('#go'), rs = $('#reset'), re = $('#res');
  if (go) go.onclick = function () { begin(next[0]); };
  if (rs) rs.onclick = function () { if (confirm('Delete all your answers and start again?')) { try { localStorage.removeItem(KEY); } catch (e) {} REC = []; location.reload(); } };
  if (re) re.onclick = results;
}
function afterSection(k) { stopTimer(); S.done[k] = 1; S.sec = ''; save(); if (SECS.every(function (s) { return S.done[s[0]]; })) results(); else home(); }

/* ---------- Listening ---------- */
function listening() {
  silenceAll(); S.sec = 'L'; S.ans.L = {}; save(); secEl.textContent = 'Listening'; nav.classList.add('pm-hide'); stopTimer();
  if (!synth && !T.audio) { screen('<div class="pm-card"><h2 class="pm-h">Audio is not available in this browser</h2><p>Please open this test in Google Chrome to take the Listening section.</p><div class="pm-row"><button class="pm-btn ghost" id="back">Back to test menu</button></div></div>'); $('#back').onclick = function () { S.sec = ''; save(); home(); }; return; }
  screen('<div class="pm-card"><h2 class="pm-h">Listening</h2><ul class="pm-list"><li>This practice test has <b>Parts 1 to 4</b> of the real test\u2019s 6 Listening parts: 24 questions.</li><li>Each recording plays <b>once</b>.</li><li>As in the real test, the questions appear <b>after</b> you hear each recording, and each set of questions has its own timer.</li><li>You cannot go back to an earlier part.</li></ul><p class="pm-note">Turn your volume up. If you cannot hear the sample sentence, check your speakers before you start.</p><div class="pm-row"><button class="pm-btn ghost" id="vt">Play a sample sentence</button><button class="pm-btn" id="ls">Start Listening</button></div></div>');
  $('#vt').onclick = function () { unlockAudio(); stopAudio = false; say('This is a sound check. If you can hear this clearly, you are ready to start.', 'F', 0); };
  $('#ls').onclick = function () { unlockAudio(); runListening(); };
}
function runListening() {
  stopAudio = false; var me = ++runId, alive = aliveFn(me);
  var parts = T.listening.parts, total = 0, step = 0, seq = Promise.resolve();
  parts.forEach(function (p) { total += p.sections.length; });
  parts.forEach(function (p) {
    seq = seq.then(function () {
      if (!alive()) return;
      screen('<div class="pm-card pm-listen"><p class="pm-eye">Listening</p><h2 class="pm-h">' + p.title + '</h2><p>' + p.intro.replace(/^Listening Part \d: [^.]+\. /, '') + '</p><div class="pm-audio"><span class="dot"></span><span>Instructions playing\u2026</span></div></div>');
      return narrate(p.intro, alive).then(function () { return wait(600); });
    });
    p.sections.forEach(function (sec, si) {
      seq = seq.then(function () {
        if (!alive()) return; step++;
        var label = p.title + (p.sections.length > 1 ? ' \u00b7 Section ' + (si + 1) + ' of ' + p.sections.length : '');
        screen('<div class="pm-card pm-listen"><p class="pm-eye">' + label + '</p><h2 class="pm-h">Listen</h2><p>' + p.context + '</p><div class="pm-audio"><span class="dot"></span><span>Recording playing. It plays once. The questions appear when it ends.</span></div><div class="pm-prog" aria-hidden="true"><i id="lprog"></i></div><p class="pm-note">Recording ' + step + ' of ' + total + '</p></div>');
        return playClip(sec.clip, sec.script, p.speakers, function (f) { var b = $('#lprog'); if (b) b.style.width = Math.round(f * 100) + '%'; }, alive)
          .then(function () { if (alive()) return askListening(p, sec, label, alive); });
      });
    });
  });
  seq.then(function () { if (alive()) afterSection('L'); });
}
function askListening(p, sec, label, alive) {
  return new Promise(function (res) {
    var root = screen('<div class="pm-card pm-qcard"><p class="pm-eye">' + label + '</p><h2 class="pm-h">Answer the questions</h2><p class="pm-note">Choose the best answer to each question. The timer at the top shows the time left for this set.</p>' + renderRadios(sec.qs, S.ans.L) + '<div class="pm-row"><button class="pm-btn" id="lnext">Next</button></div></div>');
    bindInputs(root, S.ans.L);
    var done = false;
    function go() { if (done) return; done = true; stopTimer(); res(); }
    $('#lnext').onclick = function () {
      var miss = sec.qs.filter(function (q) { return !S.ans.L[q.n]; }).length;
      if (miss && !confirm(miss + ' question' + (miss > 1 ? 's are' : ' is') + ' not answered. Move on anyway? You cannot come back.')) return;
      go();
    };
    startTimer('L' + sec.clip, sec.answerSecs, function () { if (alive()) go(); }, 20);
  });
}
RUN.L = listening;

/* ---------- Reading ---------- */
function reading() { silenceAll(); S.sec = 'R'; save(); readingPart(S.rp || 0); }
function readingPart(i) {
  var parts = T.reading.parts, p = parts[i], me = runId; S.rp = i; save();
  secEl.textContent = 'Reading \u00b7 Part ' + (i + 1) + ' of ' + parts.length;
  var nums = []; p.groups.forEach(function (g) { g.items.forEach(function (it) { nums.push(it.n); }); });
  var root = screen('<p class="pm-eye pm-pad">Reading ' + p.title + ' \u00b7 ' + p.mins + ' minutes</p><div class="pm-split"><div><div class="pm-pass"><h3>' + p.heading + '</h3>' + p.text + '</div></div><div>' +
    p.groups.map(function (g) { return renderGroup(g, S.ans.R); }).join('') +
    '<div class="pm-row"><button class="pm-btn" id="rnext">' + (i < parts.length - 1 ? 'Next part' : 'Submit Reading') + '</button></div></div></div>');
  bindInputs(root, S.ans.R, function () { drawNav(nums, S.ans.R); });
  drawNav(nums, S.ans.R);
  var done = false;
  function go() { if (done || me !== runId) return; done = true; stopTimer(); if (i < parts.length - 1) { S.rp = i + 1; save(); readingPart(i + 1); } else { nav.classList.add('pm-hide'); afterSection('R'); } }
  $('#rnext').onclick = function () {
    var miss = nums.filter(function (n) { return !S.ans.R[n]; }).length;
    if (!confirm((miss ? miss + ' question' + (miss > 1 ? 's are' : ' is') + ' not answered. ' : '') + 'You cannot come back to this part. Continue?')) return;
    go();
  };
  startTimer('R' + i, p.mins * 60, go);
}
RUN.R = reading;

/* ---------- Writing ---------- */
function writing() { silenceAll(); S.sec = 'W'; save(); nav.classList.add('pm-hide'); writingTask(S.wp || 0); }
function writingTask(i) {
  var w = T.writing[i], me = runId; S.wp = i; save();
  secEl.textContent = 'Writing \u00b7 Task ' + (i + 1) + ' of ' + T.writing.length;
  screen('<p class="pm-eye pm-pad">Writing ' + w.title + ' \u00b7 ' + w.mins + ' minutes</p><div class="pm-wr"><div class="pm-pass">' + w.prompt + '</div><div><textarea class="pm-ta" id="wta" spellcheck="false" autocomplete="off" autocorrect="off" autocapitalize="sentences" aria-label="Your answer"></textarea><div class="pm-wc" id="wwc"></div><p class="pm-note" id="wpn">There is no spell-check, as in the real test. You can copy and paste your own text inside the box, but pasting from outside the test is turned off.</p><div class="pm-row"><button class="pm-btn" id="wnext">' + (i < T.writing.length - 1 ? 'Next task' : 'Submit Writing') + '</button></div></div></div>');
  var ta = $('#wta'), own = '';
  ta.value = S.writing[w.id] || '';
  function upd() { var n = wc(ta.value), el = $('#wwc'); el.textContent = 'Word count: ' + n + (n < w.min ? '  \u00b7 aim for ' + w.min + '\u2013' + w.max : n > w.max ? '  \u00b7 over ' + w.max + ': keep it close to the limit' : ''); el.classList.toggle('pm-ok', n >= w.min && n <= w.max); }
  ta.oninput = function () { S.writing[w.id] = ta.value; upd(); save(); };
  function grab() { own = ta.value.substring(ta.selectionStart, ta.selectionEnd); }
  ta.oncopy = grab; ta.oncut = grab;
  ta.onpaste = function (e) { var t = (e.clipboardData || window.clipboardData).getData('text'); if (!own || t.replace(/\s+/g, ' ').trim() !== own.replace(/\s+/g, ' ').trim()) { e.preventDefault(); var n = $('#wpn'); n.classList.add('pm-bad'); n.textContent = 'Pasting text from outside the test is turned off. Type your answer, as in the real test.'; } };
  upd();
  var done = false;
  function go() { if (done || me !== runId) return; done = true; stopTimer(); if (i < T.writing.length - 1) { S.wp = i + 1; save(); writingTask(i + 1); } else afterSection('W'); }
  $('#wnext').onclick = function () { if (confirm('You cannot come back to this task. Continue?')) go(); };
  startTimer('W' + i, w.mins * 60, go);
}
RUN.W = writing;

/* ---------- Speaking ---------- */
var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
var stream = null, ac = null, an = null, abuf = null;
function recLang() { var l = navigator.language || ''; return /^en-(CA|US|GB|IN|AU)$/i.test(l) ? l : 'en-IN'; }
function pickMime() { if (!window.MediaRecorder || !MediaRecorder.isTypeSupported) return ''; var c = ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4', 'audio/ogg;codecs=opus']; for (var i = 0; i < c.length; i++) if (MediaRecorder.isTypeSupported(c[i])) return c[i]; return ''; }
function getMic() {
  if (stream) return Promise.resolve(stream);
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) return Promise.reject(new Error('no mic'));
  return navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } }).then(function (s) {
    stream = s;
    try { ac = new (window.AudioContext || window.webkitAudioContext)(); an = ac.createAnalyser(); an.fftSize = 1024; ac.createMediaStreamSource(s).connect(an); abuf = new Float32Array(an.fftSize); } catch (e) { an = null; }
    return s;
  });
}
function rms() { if (!an) return 0; an.getFloatTimeDomainData(abuf); var sum = 0; for (var i = 0; i < abuf.length; i++) sum += abuf[i] * abuf[i]; return Math.sqrt(sum / abuf.length); }
function releaseMic() { if (stream) stream.getTracks().forEach(function (t) { t.stop(); }); stream = null; try { ac && ac.close(); } catch (e) {} ac = an = null; }
function beep() { try { var c = ac || new (window.AudioContext || window.webkitAudioContext)(), o = c.createOscillator(), g = c.createGain(); o.frequency.value = 880; g.gain.value = 0.08; o.connect(g); g.connect(c.destination); o.start(); o.stop(c.currentTime + 0.25); } catch (e) {} }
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
  silenceAll(); S.sec = 'S'; S.speak = []; REC = []; save(); secEl.textContent = 'Speaking'; nav.classList.add('pm-hide'); stopTimer();
  screen('<div class="pm-card"><h2 class="pm-h">Speaking</h2><ul class="pm-list"><li>This practice test has <b>Tasks 1 to 4</b> of the real test\u2019s 8 Speaking tasks.</li><li>Each task has preparation time, then recording time. Recording starts automatically when preparation time ends, as in the real test.</li><li>Speak until the timer ends. In the real test you cannot stop early.</li></ul>' +
    '<p class="pm-warn"><b>Your recordings stay on this device.</b> They are not uploaded anywhere. You can play them back and share them at the end, but they are lost if you close or reload this page.</p>' +
    '<div class="pm-mic"><button class="pm-btn ghost" id="mt">Test my microphone</button><div class="pm-meter" aria-hidden="true"><i id="mlv"></i></div></div><p class="pm-note" id="mst">Allow microphone access when your browser asks.</p>' +
    '<div class="pm-row"><button class="pm-btn" id="ss">Start Speaking</button></div></div>');
  var mv = null;
  $('#mt').onclick = function () { getMic().then(function () { $('#mst').textContent = 'Say a few words. The bar should move when you speak.'; clearInterval(mv); mv = setInterval(function () { var b = $('#mlv'); if (!b) return clearInterval(mv); b.style.width = Math.min(100, Math.round(rms() * 900)) + '%'; }, 100); }, function () { $('#mst').textContent = 'The microphone is blocked or not available. Allow it in your browser settings, or carry on and type your answers instead.'; }); };
  $('#ss').onclick = function () {
    clearInterval(mv); var me = ++runId;
    getMic().catch(function () { return null; }).then(function () { if (me === runId) runSpeaking(0, me); });
  };
}
function runSpeaking(i, me) {
  if (me !== runId) return;
  var tasks = T.speaking;
  if (i >= tasks.length) { releaseMic(); afterSection('S'); return; }
  var t = tasks[i];
  secEl.textContent = 'Speaking \u00b7 Task ' + (i + 1) + ' of ' + tasks.length;
  screen('<div class="pm-card pm-spk"><p class="pm-eye">Speaking ' + t.title + '</p><p class="pm-sq">' + t.q + '</p>' + (t.scene ? '<div class="pm-scene-w">' + T.scene + '</div>' : '') +
    '<div class="pm-stage" id="stg"><div class="pm-st-h"><b id="stl">Preparation time</b><span class="pm-st-t" id="stt"></span></div><div class="pm-prog"><i id="stb"></i></div><p class="pm-note" id="stn">Plan what you will say. Recording starts automatically.</p></div>' +
    '<div id="sout"></div></div>');
  countdown(t.prep, $('#stt'), $('#stb'), me).then(function () { if (me === runId) return record(t, i, me); }).then(function (r) {
    if (!r || me !== runId) return;
    S.speak[i] = { id: t.id, title: t.title, q: t.q, a: r.text, typed: r.typed, m: r.m, secs: t.speak }; save();
    var last = i === tasks.length - 1;
    $('#stg').innerHTML = '<p class="pm-done">\u2714 Task ' + (i + 1) + ' finished.' + (REC[i] ? ' Your recording is kept on this device until the end of the test.' : '') + '</p><div class="pm-row"><button class="pm-btn" id="snx">' + (last ? 'Finish Speaking' : 'Continue to Task ' + (i + 2)) + '</button></div>';
    $('#sout').innerHTML = '';
    $('#snx').onclick = function () { runSpeaking(i + 1, me); };
  });
}
function record(t, i, me) {
  return new Promise(function (res) {
    var chunks = [], mr = null, recog = null, txt = '', finalTx = '', ended = false, recStopped = true, typedBox = null;
    var speakMs = 0, startedV = false, silent = 0, pauses = 0, longest = 0, floor = null, first = 0, lastV = 0, t0 = Date.now(), meter;
    $('#stl').textContent = 'Recording'; $('#stg').classList.add('pm-live'); $('#stn').innerHTML = '<span class="dot"></span> Speak now. Recording ends when the timer reaches zero. <button type="button" class="pm-link" id="sfin">Finish early</button>';
    beep();
    if (stream && window.MediaRecorder) {
      try {
        var mime = pickMime(); mr = mime ? new MediaRecorder(stream, { mimeType: mime }) : new MediaRecorder(stream);
        mr.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); };
        mr.onstop = function () { if (chunks.length) { var b = new Blob(chunks, { type: mr.mimeType || mime || 'audio/webm' }); REC[i] = { blob: b, url: URL.createObjectURL(b), type: b.type, title: t.title }; } recStopped = true; maybeDone(); };
        mr.start(1000); recStopped = false;
      } catch (e) { mr = null; recStopped = true; }
    }
    if (an) meter = setInterval(function () {
      var v = rms(); if (floor === null || v < floor) floor = v; else floor += (v - floor) * 0.004;
      if (v > Math.max(0.012, floor * 3)) { speakMs += 100; if (!first) first = Date.now(); if (startedV && silent >= 1500) { pauses++; longest = Math.max(longest, silent); } silent = 0; startedV = true; lastV = Date.now(); }
      else if (startedV) silent += 100;
    }, 100);
    var out = $('#sout');
    if (Rec && stream) {
      out.innerHTML = '<div class="pm-tr" id="stx">(Your words will appear here as you speak.)</div>';
      try {
        recog = new Rec(); recog.lang = recLang(); recog.continuous = true; recog.interimResults = true;
        recog.onresult = function (e) { var interim = ''; for (var k = e.resultIndex; k < e.results.length; k++) { if (e.results[k].isFinal) finalTx += e.results[k][0].transcript + ' '; else interim += e.results[k][0].transcript; } txt = finalTx + interim; var el = $('#stx'); if (el) el.textContent = txt; };
        recog.onend = function () { if (!ended && me === runId) try { recog.start(); } catch (e) {} };
        recog.start();
      } catch (e) { recog = null; }
    }
    if (!recog) {
      out.innerHTML = '<label class="pm-note" for="styp">' + (stream ? 'Live transcription needs Google Chrome. ' : 'No microphone, so nothing is being recorded. ') + 'Type what you said (or would say) so it can be marked:</label><textarea class="pm-ta pm-ta-s" id="styp" autocomplete="off"></textarea>';
      typedBox = $('#styp');
    }
    var cd = countdown(t.speak, $('#stt'), $('#stb'), me);
    $('#sfin').onclick = function () { if (confirm('Finish this recording now? In the real test the recording runs until the timer ends.') && skipCount) skipCount(); };
    var finished = false, wantTyped = false;
    function finish(typed) { wantTyped = typed; finished = true; maybeDone(); }
    function maybeDone() {
      if (!finished || !recStopped) return; finished = false;
      var m = an ? { speak: Math.round(speakMs / 1000), span: first ? Math.round(((lastV || Date.now()) - first) / 1000) : 0, pauses: pauses, longest: Math.round(longest / 100) / 10, start: first ? Math.round((first - t0) / 100) / 10 : null } : null;
      res({ text: (wantTyped && typedBox ? typedBox.value : txt).trim(), typed: !!wantTyped, m: m });
    }
    cd.then(function () {
      ended = true; clearInterval(meter);
      try { recog && recog.stop(); } catch (e) {}
      try { if (mr && mr.state !== 'inactive') mr.stop(); else recStopped = true; } catch (e) { recStopped = true; }
      setTimeout(function () { recStopped = true; maybeDone(); }, 4000);   /* never hang if a browser does not fire onstop */
      if (me !== runId) return;
      $('#stg').classList.remove('pm-live');
      if (typedBox) {
        $('#stg').innerHTML = '<p class="pm-done">Time is up. Finish typing, then continue.</p><div class="pm-row"><button class="pm-btn" id="stc">Save my answer</button></div>';
        $('#stc').onclick = function () { typedBox.readOnly = true; finish(true); };
      } else { setTimeout(function () { finish(false); }, 500); }
    });
  });
}
RUN.S = speaking;

/* ---------- AI marking ---------- */
function aiScore(kind, prompt, text, metrics) {
  return fetch('/api/celpip-score', { method: 'POST', headers: { 'Content-Type': 'application/json', 'x-pe-key': window.PE_KEY || '' }, body: JSON.stringify({ kind: kind, prompt: plain(prompt), text: text, metrics: metrics || '' }) })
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
function results() {
  stopTimer(); silenceAll(); nav.classList.add('pm-hide'); secEl.textContent = 'Your results';
  var li = lItems(), ri = rItems();
  function markAll(items, store) { var c = 0; items.forEach(function (x) { x.given = store[x.it.n] || ''; x.ok = x.given === x.it.a; if (x.ok) c++; }); return c; }
  var lc = markAll(li, S.ans.L), rc = markAll(ri, S.ans.R);
  var Lv = S.done.L ? levelFrom(lc, li.length, L_TAB) : null, Rv = S.done.R ? levelFrom(rc, ri.length, R_TAB) : null;
  S.results.L = Lv; S.results.R = Rv; S.results.Lc = lc; S.results.Rc = rc; save();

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
      return '<h4 class="pm-rvh">' + p.title + '</h4>' + p.sections.map(function (s, si) { return (p.sections.length > 1 ? '<p class="pm-note"><b>Section ' + (si + 1) + '</b></p>' : '') + '<div class="pm-tx">' + s.script.map(function (l) { return '<p><b>' + esc((p.speakers[l[0]] || {}).name || l[0]) + ':</b> ' + esc(l[1]) + '</p>'; }).join('') + '</div>'; }).join('');
    }).join('') + '</details>';
  }
  function card(id, label, v, sub) {
    return '<div class="pm-band"><b id="' + id + '">' + (v === undefined ? '\u2026' : lvTxt(v)) + '</b><span>' + label + '<br>' + sub + '</span><small id="' + id + 'c">' + (v != null ? clbTxt(v) : '') + '</small></div>';
  }
  var recs = REC.filter(Boolean);
  var root = screen('<div class="pm-res"><div class="pm-card" style="max-width:none"><h2 class="pm-h">Your estimated CELPIP levels</h2><p>' + esc(user.name) + ' \u00b7 ' + esc(T.title) + '</p>' +
    '<div class="pm-bands">' +
      card('bl', 'Listening', S.done.L ? Lv : null, S.done.L ? lc + '/' + li.length + ' correct' : 'Not taken') +
      card('br', 'Reading', S.done.R ? Rv : null, S.done.R ? rc + '/' + ri.length + ' correct' : 'Not taken') +
      card('bw', 'Writing', S.done.W ? undefined : null, S.done.W ? 'AI estimate' : 'Not taken') +
      card('bs', 'Speaking', S.done.S ? undefined : null, S.done.S ? 'AI estimate' : 'Not taken') +
      '<div class="pm-band all"><b id="bo">\u2026</b><span>Lowest skill</span><small id="boc"></small></div></div>' +
    '<p class="pm-note">CELPIP levels match CLB levels (CELPIP 7 = CLB 7). For Canada PR, each skill must meet the minimum on its own, so your lowest skill matters most. These are <b>estimates from a shorter practice test, not official CELPIP scores</b>: Listening is estimated from 24 questions instead of 38, both Listening and Reading use an approximate conversion table, and Writing and Speaking are estimated by AI against the four CELPIP rating areas.</p>' +
    '<div class="pm-row"><a class="pm-btn green" id="wa" target="_blank" rel="noopener">Send my answers to PrepEve on WhatsApp</a><button class="pm-btn ghost" id="again">Back to test menu</button></div>' +
    '<p class="pm-note">This opens WhatsApp with your levels, your Writing and your Speaking transcripts ready to send. Nothing is sent until you press send in WhatsApp. If you also want a trainer to hear your Speaking, share your recordings in the same chat.</p></div>' +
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
    var files = []; REC.forEach(function (r, k) { if (!r) return; var ext = /mp4/.test(r.type) ? 'm4a' : /ogg/.test(r.type) ? 'ogg' : 'webm'; files.push(new File([r.blob], 'celpip-practice-speaking-task' + (k + 1) + '.' + ext, { type: r.type })); });
    if (navigator.canShare && navigator.canShare({ files: files })) {
      navigator.share({ files: files, title: 'My CELPIP practice Speaking recordings', text: 'My Speaking recordings from the PrepEve CELPIP practice test.' }).catch(function () {});
    } else {
      $('#dls').innerHTML = '<p class="pm-note">Sharing files is not supported in this browser. Download each recording, then attach it in WhatsApp:</p>' + files.map(function (f) { return '<a class="pm-btn ghost pm-sm" download="' + f.name + '" href="' + URL.createObjectURL(f) + '">Download ' + esc(f.name) + '</a>'; }).join('');
    }
  };

  /* AI marking for Writing and Speaking */
  function crit(o) { return '<div class="pm-crit">' + Object.keys(o.criteria).map(function (k) { return '<span>' + esc(k) + '</span><b>' + lvTxt(o.criteria[k]) + '</b>'; }).join('') + '</div><ul>' + (o.feedback || []).map(function (f) { return '<li>' + esc(f) + '</li>'; }).join('') + '</ul>'; }
  function fill(id, html) { if (me === runId && $(id, root)) $(id, root).innerHTML = html; }
  function fail(id, what) { fill(id, '<div class="pm-fb"><h3>' + what + '</h3><p>AI marking is not available right now, so no estimate was made. You can send your answers on WhatsApp instead.</p></div>'); }
  var W = T.writing;
  var hasW = S.done.W && W.some(function (w) { return wc(S.writing[w.id]) > 0; });
  var wP = !S.done.W ? Promise.resolve() : !hasW ? Promise.resolve().then(function () { S.results.W = 0; fill('#wfb', '<div class="pm-fb"><h3>Writing</h3><p>Nothing was written, so this is reported as M (minimal).</p></div>'); }) :
    (S.results.wfb ? Promise.resolve(S.results.wfb) : Promise.all(W.map(function (w) { return aiScore(w.id === 'W1' ? 'writing_email' : 'writing_survey', w.prompt, S.writing[w.id] || ''); })))
    .then(function (a) { if (!a) return; S.results.wfb = a; var v = Math.round(a.reduce(function (s, x) { return s + x.level; }, 0) / a.length); S.results.W = v; save();
      fill('#wfb', a.map(function (x, k) { return '<div class="pm-fb"><h3>Writing ' + W[k].title + ': level ' + lvTxt(x.level) + '</h3>' + crit(x) + '</div>'; }).join('')); })
    .catch(function () { S.results.W = null; fail('#wfb', 'Writing'); });
  var hasS = S.done.S && S.speak.some(function (x) { return x && wc(x.a) > 0; });
  var sP = !S.done.S ? Promise.resolve() : !hasS ? Promise.resolve().then(function () { S.results.S = 0; fill('#sfb', '<div class="pm-fb"><h3>Speaking</h3><p>No words were captured, so this is reported as M (minimal). Use Google Chrome for live transcription, or type your answers when asked.</p></div>'); }) :
    (S.results.sfb ? Promise.resolve(S.results.sfb) : aiScore('speaking', 'CELPIP-General Speaking Tasks 1 to 4' + (T.sceneText ? '\n\nWhat the picture for Tasks 3 and 4 shows (use this to judge whether the description and predictions fit the picture): ' + T.sceneText : ''), speakSummary()))
    .then(function (a) { if (!a) return; S.results.sfb = a; S.results.S = a.level; save();
      fill('#sfb', '<div class="pm-fb"><h3>Speaking: level ' + lvTxt(a.level) + '</h3>' + crit(a) + '<p class="pm-note">This estimate is made from the transcript and the timing of your recordings. It cannot fully judge pronunciation or tone, which count towards Listenability in the real test.</p></div>'); })
    .catch(function () { S.results.S = null; fail('#sfb', 'Speaking'); });
  Promise.all([wP, sP]).then(function () {
    if (me !== runId) return;
    function put(id, v, done) { if (!done) return; $('#' + id).textContent = v == null ? 'Not scored' : lvTxt(v); $('#' + id + 'c').textContent = v == null ? '' : clbTxt(v); }
    put('bw', S.results.W, S.done.W); put('bs', S.results.S, S.done.S);
    var vals = ['L', 'R', 'W', 'S'].map(function (k) { return S.done[k] ? S.results[k] : undefined; });
    var all = vals.every(function (v) { return v != null; });
    var low = all ? Math.min.apply(null, vals) : null;
    $('#bo').textContent = all ? lvTxt(low) : '\u2014'; $('#boc').textContent = all ? clbTxt(low) : (Object.keys(S.done).length < 4 ? 'Full test only' : 'Needs all four');
    var ws = []; if (S.results.wfb) ws.push('Writing: ' + lowest(S.results.wfb)); if (S.results.sfb) ws.push('Speaking: ' + lowest([S.results.sfb]));
    if (ws.length) fill('#wsnext', '<p><b>Writing and Speaking.</b> Your lowest rating area: ' + ws.join(' \u00b7 ') + '. The feedback points above say what to change.</p>');
    var sum = 'CELPIP practice ' + T.id + ': L ' + lvTxt(S.results.L) + (S.done.L ? ' (' + lc + '/' + li.length + ')' : '') + ', R ' + lvTxt(S.results.R) + (S.done.R ? ' (' + rc + '/' + ri.length + ')' : '') + ', W ' + lvTxt(S.results.W) + ', S ' + lvTxt(S.results.S);
    if (!S.results.sent) { track('done', sum); S.results.sent = 1; save(); }
    var msg = 'Hi PrepEve! I ' + (Object.keys(S.done).length < 4 ? 'practised part of ' : 'took ') + 'the ' + T.title + ' (estimated levels, not official).\n' + sum;
    W.forEach(function (w) { if (S.writing[w.id]) msg += '\n\nWriting ' + w.title + ':\n' + S.writing[w.id].slice(0, 1600); });
    S.speak.forEach(function (x) { if (x) msg += '\n\nSpeaking ' + x.title + ' (transcript' + (x.typed ? ', typed' : '') + '):\n' + (x.a || '(nothing captured)').slice(0, 900); });
    if (recs.length) msg += '\n\nI will share my Speaking recordings in this chat.';
    $('#wa').href = WA + encodeURIComponent(msg);
  });
}

/* ---------- lead tracking: off while private ---------- */
function track(stage, sum) {
  if (PRIV) return;
  if (typeof window.gtag === 'function') window.gtag('event', stage === 'start' ? 'mock_test_start' : 'mock_test_complete', { test_id: T.id });
  if (!user.phone) return;
  var band = stage === 'start' ? 'Started ' + T.id : sum;
  var url = SHEET + '?name=' + encodeURIComponent(user.name) + '&phone=' + encodeURIComponent(user.phone) + '&band=' + encodeURIComponent(band) + '&source=' + encodeURIComponent('celpip-mock-test-1') + '&t=' + Date.now();
  try { fetch(url, { method: 'GET', mode: 'no-cors', keepalive: true }).catch(function () {}); } catch (e) {}
}

window.addEventListener('beforeunload', function (e) { if ((S.sec && !S.done[S.sec]) || REC.some(Boolean)) { e.preventDefault(); e.returnValue = ''; } });
if (S.sec === 'R' && !S.done.R) reading(); else if (S.sec === 'W' && !S.done.W) writing(); else { if (S.sec === 'L' || S.sec === 'S') { S.sec = ''; save(); } home(); }
});
