/* PrepEve IELTS mock test engine */
(window.PE_GATE || Promise.resolve()).then(function () {
'use strict';
var PRIV = !!window.PE_PRIVATE, HUB = PRIV ? '/practice-room' : '/ielts-mock-test/start';
var T = window.PE_TEST, $ = function (s, r) { return (r || document).querySelector(s); };
var SHEET = 'https://script.google.com/macros/s/AKfycbxV6D1QlPWjlPg7QNH4RBQb3PoyisOElpEaKW_mbFkVkyeBfIJKPi7eiGfO42jUSTYLzg/exec';
var WA = 'https://wa.me/919877714284?text=';
var KEY = (PRIV ? 'pe_room_' : 'pe_mock_') + T.id;
var user = {}; try { user = JSON.parse(localStorage.getItem('pe_mock_user') || '{}') || {}; } catch (e) {}
if (PRIV) user = { name: 'Tester', phone: '' };
/* browsers that block storage come from the sign-up page with ?go=1 */
if (!user.name && /[?&]go=1/.test(location.search)) user = { name: 'Guest', phone: '' };
if (!user.name) { location.replace(HUB + '?need=1'); return; }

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
function norm(v) { return String(v || '').toLowerCase().replace(/[\u2019']/g, "'").replace(/[^a-z0-9'. ]+/g, ' ').replace(/\.(?!\d)/g, ' ').replace(/\s+/g, ' ').trim(); }
function isRight(given, correct) {
  if (Array.isArray(correct)) { var g = norm(given); return correct.some(function (c) { return norm(c) === g || norm(c).replace(/^(the|a|an) /, '') === g.replace(/^(the|a|an) /, ''); }); }
  return String(given || '').toUpperCase() === String(correct).toUpperCase();
}

/* ---------- question rendering ---------- */
function renderGroup(g, store) {
  var h = '<div class="pm-g"><p class="ins">Questions ' + g.from + (g.to > g.from ? '\u2013' + g.to : '') + '. ' + g.instructions + '</p>';
  function v(n) { return store[n] || ''; }
  if (g.type === 'gap') {
    if (g.svg) h += '<div class="pm-fig">' + g.svg + '</div>';
    h += g.html.replace(/\[\[(\d+)\]\]/g, function (m, n) { return '<input class="pm-in" data-q="' + n + '" placeholder="' + n + '" value="' + esc(v(n)) + '" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" aria-label="Question ' + n + '">'; });
  } else if (g.type === 'mcq') {
    g.items.forEach(function (it) {
      h += '<div class="pm-q" id="q' + it.n + '"><span class="qn">' + it.n + '</span>' + it.q + '<div class="opts">';
      it.o.forEach(function (o, i) { var L = 'ABCD'[i]; h += '<label><input type="radio" name="q' + it.n + '" data-q="' + it.n + '" value="' + L + '"' + (v(it.n) === L ? ' checked' : '') + '> <b>' + L + '</b>&nbsp;' + o + '</label>'; });
      h += '</div></div>';
    });
  } else if (g.type === 'multi') {
    h += '<div class="pm-q" id="q' + g.from + '"><span class="qn wide">' + g.from + '\u2013' + g.to + '</span>' + g.q + '<div class="opts">';
    g.o.forEach(function (o, i) { var L = 'ABCDEFG'[i]; h += '<label><input type="checkbox" data-multi="' + g.from + ',' + g.to + '" value="' + L + '"' + (v(g.from) === L || v(g.to) === L ? ' checked' : '') + '> <b>' + L + '</b>&nbsp;' + o + '</label>'; });
    h += '</div></div>';
  } else {
    var opts = g.type === 'tfng' ? (g.yn ? ['YES', 'NO', 'NOT GIVEN'] : ['TRUE', 'FALSE', 'NOT GIVEN'])
      : g.type === 'headings' ? g.list.map(function (x) { return x.split(/\s+/)[0]; }) : g.letters.split('');
    if (g.svg) h += '<div class="pm-fig">' + g.svg + '</div>';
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
  root.addEventListener('change', function (e) {
    var m = e.target.getAttribute('data-multi'); if (!m) return;
    var ns = m.split(','), on = [].filter.call(root.querySelectorAll('[data-multi="' + m + '"]'), function (x) { return x.checked; });
    if (on.length > 2) { e.target.checked = false; on = on.filter(function (x) { return x !== e.target; }); }
    ns.forEach(function (n, i) { store[n] = on[i] ? on[i].value : ''; }); save(); drawNav(from, to, store);
  });
  root.addEventListener('change', function (e) { var q = e.target.getAttribute('data-q'); if (!q) return; store[q] = e.target.value; save(); drawNav(from, to, store); });
}
function drawNav(from, to, store, extra) {
  var bs = nav.querySelectorAll('[data-go]');
  if (bs.length === to - from + 1 && bs[0].getAttribute('data-go') === String(from) && nav.getAttribute('data-sec') === S.sec && !extra) {
    [].forEach.call(bs, function (b, i) { b.classList.toggle('ans', !!store[from + i]); }); nav.classList.remove('pm-hide'); return;
  }
  nav.setAttribute('data-sec', S.sec);
  var h = '<div class="pm-nums">';
  for (var n = from; n <= to; n++) h += '<button type="button" data-go="' + n + '" class="' + (store[n] ? 'ans ' : '') + (S.flag[S.sec + n] ? 'flag' : '') + '">' + n + '</button>';
  nav.innerHTML = h + '</div>' + (extra || '');
  nav.classList.remove('pm-hide');
}
nav.addEventListener('click', function (e) {
  var n = e.target.getAttribute('data-go'); if (!n) return;
  if (S.sec === 'L' || S.sec === 'R') { var part = findPart(+n); if (part !== curPart) showPart(part); }
  var el = document.querySelector('[data-q="' + n + '"]') || document.querySelector('[data-multi^="' + n + ',"],[data-multi$=",' + n + '"]'); if (el) { el.scrollIntoView({ block: 'center', behavior: 'smooth' }); setTimeout(function () { el.focus(); }, 300); }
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
function sayAll(lines, g) { return Array.isArray(lines) ? lines.reduce(function (p, x) { return p.then(function () { return stopAudio ? null : say(x[1], x[0]); }); }, Promise.resolve()) : say(lines, g); }
var stopAudio = false;
/* recorded audio: one shared element, unlocked by the first click (needed on iPhone) */
var player = new Audio(); player.preload = 'auto';
function unlockAudio() { try { player.src = '/assets/mock/audio/silence.mp3'; var p = player.play(); if (p) p.catch(function () {}); } catch (e) {} }
function play(name, fallbackText, g) {
  if (!T.audio) return sayAll(fallbackText, g);
  return new Promise(function (res) {
    if (stopAudio) return res();
    var done = false; function end() { if (done) return; done = true; player.onended = player.onerror = null; res(); }
    player.onended = end;
    player.onerror = function () { if (done) return; done = true; player.onended = player.onerror = null; sayAll(fallbackText, g).then(res); };
    player.src = T.audio + name + '.mp3';
    var p = player.play(); if (p) p.catch(function () { if (!done) { done = true; player.onended = player.onerror = null; sayAll(fallbackText, g).then(res); } });
  });
}
/* on-screen AI examiner: T.video = { path, clips: [names with a video] }. Any clip without a video plays as sound over the listening loop. */
var VID = {}, VURL = {};
function stage() { return !T.video ? '' : '<div class="pm-ex"><video id="exi" muted loop autoplay playsinline preload="auto" aria-hidden="true" poster="' + T.video.path + 'poster.jpg" src="' + T.video.path + 'idle.mp4"></video><video id="ext" playsinline preload="auto" aria-hidden="true"></video><span class="pm-ex-tag">AI examiner</span><span class="pm-ex-st" id="exst"></span></div>'; }
function exState(t) { var e = $('#exst'); if (e) e.textContent = t; }
function hasVid(n) { return !!T.video && T.video.clips.indexOf(n) >= 0; }
/* load a clip in advance, so she answers without a delay */
function fetchVid(n) { if (hasVid(n) && !VID[n]) VID[n] = fetch(T.video.path + n + '.mp4').then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (b) { VURL[n] = URL.createObjectURL(b); }).catch(function () { VID[n] = null; }); }
/* must reach v.play() without waiting: iPhones only allow sound that starts directly from the tap */
function speakEx(name, text) {
  var v = $('#ext'), i = $('#exi'); exState('Speaking'); if (i && i.paused) { var q = i.play(); if (q) q.catch(function () {}); }
  function sound() { return play(name, text, 'F'); }
  if (!v || !hasVid(name)) return sound().then(function () { exState(''); });
  return new Promise(function (res) {
    var done = false, slow;
    function off() { clearTimeout(slow); v.onended = v.onerror = v.onplaying = null; v.classList.remove('on'); }
    function bad() { if (done) return; done = true; off(); try { v.pause(); } catch (e) {} sound().then(res); }
    v.onplaying = function () { clearTimeout(slow); v.classList.add('on'); }; v.onended = function () { if (done) return; done = true; off(); res(); }; v.onerror = bad;
    slow = setTimeout(bad, 8000);
    v.muted = false; v.src = VURL[name] || T.video.path + name + '.mp4'; var p = v.play(); if (p) p.catch(bad);
  }).then(function () { exState(''); });
}
var CL = T.full ? { start: 's0', intro: function (i) { return 'p' + i + 'i'; }, part: function (i, h) { return 'p' + i + (h || 'a'); }, mid: function (i) { return 'p' + i + 'm'; }, end: function (i) { return 'p' + i + 'e'; }, fin: 's9',
    x0: 'x0', x1: function (i) { return 'x1_' + (i + 1); }, card: 'x2c', go: 'x2g', follow: 'x2f', x3: 'x3i', q3: function (i) { return 'x3_' + (i + 1); }, bye: 'x9', next: 'xt' }
  : { start: 'narr0', intro: function (i) { return 'narr' + (2 * i - 1); }, part: function (i) { return 'part' + i; }, end: function (i) { return 'narr' + 2 * i; }, fin: 'narr9',
    x0: 'exam0', x1: function (i) { return 'exam' + (1 + i); }, card: 'exam6', go: 'exam7', x3: 'exam8', q3: function (i) { return 'exam' + (9 + i); }, bye: 'exam13' };
function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

/* ---------- screens ---------- */
/* each screen gets its own element, so listeners from an earlier section can never write into the next one */
function screen(html) { main.innerHTML = '<div id="pm-scr">' + html + '</div>'; window.scrollTo(0, 0); }

function home(msg) {
  S.sec = ''; msg = typeof msg === 'string' ? msg : '';
  stopTimer(); nav.classList.add('pm-hide'); secEl.textContent = '';
  var secs = [['L', 'Listening', '~30 min, 40 questions'], ['R', 'Reading', '60 min, 40 questions'], ['W', 'Writing', '60 min, 2 tasks'], ['S', 'Speaking', 'about ' + (T.full ? '15' : '12') + ' min, 3 parts']];
  var next = secs.filter(function (s) { return !S.done[s[0]]; })[0], any = Object.keys(S.done).length;
  screen('<div class="pm-card">' + (msg ? '<p class="pm-warn" role="status">' + msg + '</p>' : '') + '<h1>' + T.title + '</h1><p>' + (T.full ? 'This test follows the real computer-delivered IELTS: the same sections, timings and word limits, with texts and recordings of exam length.' : 'This test uses the same sections, question types and timings as the computer-delivered IELTS.') + ' Take the full test in one sitting, or practise just one section.</p>' + (T.full ? '' : '<p class="pm-warn">The reading texts and recordings in this version are shorter than in the real exam, so your band here may be higher than on test day.</p>') +
    (S.module ? '<p><b>Module:</b> ' + (S.module === 'A' ? 'Academic' : 'General Training') + (S.done.R || S.done.W ? '' : ' <button type="button" class="pm-link" id="chg">Change</button>') + '</p>' :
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
    if (k === 'S') { S.speak = []; recs = []; }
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
  /* Listening and Speaking are the same in both versions; Reading and Writing start again after a change */
  var cg = $('#chg');
  if (cg) cg.onclick = function () { if ((Object.keys(S.ans.R).length || S.writing.t1 || S.writing.t2) && !confirm('Change the test type? Your Reading and Writing answers so far will be cleared.')) return; S.module = ''; S.sec = ''; S.ans.R = {}; S.writing = { t1: '', t2: '' }; delete S.left.R; delete S.left.W; save(); home(); };
}

/* ---------- Listening ---------- */
var curPart = 0, curParts = null;
function findPart(n) { for (var i = 0; i < curParts.length; i++) { var g = curParts[i].groups; if (n >= g[0].from && n <= g[g.length - 1].to) return i; } return 0; }
function showPart(i) {
  curPart = i;
  [].forEach.call(document.querySelectorAll('.pm-part'), function (el, k) { el.classList.toggle('pm-hide', k !== i); });
  [].forEach.call(document.querySelectorAll('.pm-tabs button'), function (b, k) { b.classList.toggle('on', k === i); });
  /* bring this part's question numbers into view in the bottom bar */
  var first = curParts[i].groups[0].from, nb = nav.querySelectorAll('button')[first - 1];
  if (nb && nb.offsetParent) nb.parentNode.scrollLeft = nb.offsetLeft - nb.parentNode.offsetLeft - 8;
}
function listening() {
  S.sec = 'L'; save(); secEl.textContent = 'Listening'; curParts = T.listening.parts; stopAudio = false;
  if (!synth && !T.audio) { screen('<div class="pm-card"><h2>Audio is not supported in this browser</h2><p>Please open this test in Google Chrome to take the Listening section.</p></div>'); return; }
  nav.classList.add('pm-hide');
  screen('<div class="pm-card"><h2>Check your sound first</h2><p>Put on headphones if you have them, then play the sample. Set the volume so that you hear every word. You will hear each recording <b>once only</b>.</p><div class="pm-row"><button class="pm-btn ghost" id="lchk">Play a sample</button><button class="pm-btn" id="lgo">Start Listening</button></div></div>');
  $('#lchk').onclick = function () { unlockAudio(); play(CL.start, 'You will hear a number of different recordings and you will have to answer questions on what you hear.', 'M'); };
  $('#lgo').onclick = function () { try { player.onended = player.onerror = null; player.pause(); } catch (e) {} if (synth) synth.cancel(); listeningRun(); };
}
var runId = 0;
function listeningScreen() {
  var h = '<div class="pm-audio" id="aud"><span class="dot"></span><span id="audtx">Get ready. The recording will start shortly.</span></div><div class="pm-tabs">' +
    curParts.map(function (p, i) { return '<button type="button" data-p="' + i + '">' + p.title + '</button>'; }).join('') + '</div>';
  curParts.forEach(function (p, i) { h += '<div class="pm-part"><h3>' + p.title + '</h3>' + p.groups.map(function (g) { return renderGroup(g, S.ans.L); }).join('') + '</div>'; });
  h += '<div class="pm-row"><button class="pm-btn ghost pm-hide" id="lfin">Submit Listening</button><button type="button" class="pm-link" id="lout">Stop and go to the menu</button></div>';
  screen(h); showPart(0); bindInputs($('#pm-scr'), S.ans.L, 1, 40); drawNav(1, 40, S.ans.L);
  main.querySelector('.pm-tabs').onclick = function (e) { var p = e.target.getAttribute('data-p'); if (p != null) showPart(+p); };
  $('#lfin').onclick = function () { if (confirm('Submit your Listening answers?')) finishL(); };
  $('#lout').onclick = function () {
    if (!confirm('Stop Listening? You will have to start this section again from the beginning.')) return;
    runId++; stopAudio = true; if (synth) synth.cancel(); try { player.pause(); } catch (e) {} stopTimer(); delete S.left.Lr; home(); save();
  };
}
function listeningCheck() {
  $('#aud').innerHTML = '<span>\u23f1 Recording finished. You have 2 minutes to check your answers.</span>';
  $('#lfin').classList.remove('pm-hide');
  startTimer('Lr', 120, function () { finishL(UP); });
}
function listeningRun() {
  var me = ++runId; function dead() { return stopAudio || me !== runId; }
  unlockAudio();
  delete S.left.Lr; save(); listeningScreen();
  timerEl.textContent = 'Audio';
  (async function () {
    await wait(800);
    await play(CL.start, 'You will hear a number of different recordings and you will have to answer questions on what you hear. You will hear each recording once only. At the end of the test, you will have two minutes to check your answers.', 'M');
    for (var i = 0; i < curParts.length && !dead(); i++) {
      var p = curParts[i]; showPart(i);
      var pre = p.split ? 30 : T.full ? 45 : 30;
      $('#audtx').textContent = p.title + ': read the questions (' + pre + ' seconds)';
      var k = p.split || p.script.length, half = !!p.split, live = function () { $('#audtx').textContent = p.title + ': recording playing. Answer as you listen.'; };
      await play(CL.intro(i + 1), p.intro, 'M'); await wait(pre * 1000);
      if (dead()) return; live();
      await play(CL.part(i + 1, 'a'), p.script.slice(0, k), 'M');
      if (half && !dead()) {
        $('#audtx').textContent = p.title + ': read the next questions (30 seconds)';
        await play(CL.mid(i + 1), p.intro2, 'M'); await wait(30000);
        if (dead()) return; live();
        await play(CL.part(i + 1, 'b'), p.script.slice(k), 'M');
      }
      if (dead()) return;
      await play(CL.end(i + 1), 'That is the end of ' + p.title + '.', 'M');
      if (i < curParts.length - 1) { $('#audtx').textContent = 'Check your answers for ' + p.title + ' (20 seconds)'; await wait(20000); }
    }
    if (dead()) return;
    await play(CL.fin, 'That is the end of the listening test. You now have two minutes to check your answers.', 'M');
    listeningCheck();
  })();
}
var UP = 'Time is up. Your answers for this section are submitted.';
function leave() { stopTimer(); home('Your answers are saved. The clock stops until you come back to this section.'); save(); }
function finishL(m) { runId++; stopAudio = true; if (synth) synth.cancel(); try { player.pause(); } catch (e) {} stopTimer(); S.done.L = 1; home(m); save(); }

/* ---------- Reading ---------- */
function reading() {
  S.sec = 'R'; save(); secEl.textContent = 'Reading';
  var R = S.module === 'A' ? T.readingA : T.readingG; curParts = R.passages;
  var h = '<div class="pm-tabs">' + R.passages.map(function (p, i) { return '<button type="button" data-p="' + i + '">' + p.title + '</button>'; }).join('') + '</div>';
  R.passages.forEach(function (p) {
    h += '<div class="pm-part pm-split"><div><div class="pm-pass"><h3>' + p.heading + '</h3>' + p.text + '</div></div><div>' + p.groups.map(function (g) { return renderGroup(g, S.ans.R); }).join('') + '</div></div>';
  });
  h += '<div class="pm-row"><button class="pm-btn ghost" id="rfin">Submit Reading</button><button type="button" class="pm-link" id="rout">Save and go to the menu</button></div><p class="pm-note">Select words in the text to highlight them. Tap a highlight to remove it.</p>';
  screen(h); showPart(0); bindInputs($('#pm-scr'), S.ans.R, 1, 40); drawNav(1, 40, S.ans.R);
  main.querySelector('.pm-tabs').onclick = function (e) { var p = e.target.getAttribute('data-p'); if (p != null) { showPart(+p); window.scrollTo(0, 0); } };
  highlighter($('#pm-scr'));
  $('#rfin').onclick = function () { if (confirm('Submit your Reading answers? You cannot come back.')) finishR(); };
  $('#rout').onclick = leave;
  startTimer('R', 3600, function () { finishR(UP); });
}
function highlighter(root) {
  var b = document.createElement('button'); b.type = 'button'; b.className = 'pm-hl pm-hide'; b.textContent = 'Highlight'; root.appendChild(b); var rg = null;
  function check() {
    var se = window.getSelection(); if (!se || se.isCollapsed || !se.rangeCount) { b.classList.add('pm-hide'); return; }
    var r = se.getRangeAt(0), n = r.commonAncestorContainer; n = n.nodeType === 1 ? n : n.parentNode;
    if (!n.closest || !n.closest('.pm-pass')) { b.classList.add('pm-hide'); return; }
    rg = r.cloneRange(); var q = r.getBoundingClientRect(); b.classList.remove('pm-hide');
    b.style.left = Math.max(8, Math.min(innerWidth - 110, q.left + q.width / 2 - 50)) + 'px'; b.style.top = Math.min(innerHeight - 120, q.bottom + 10) + 'px';
  }
  if (document.peHl) document.removeEventListener('selectionchange', document.peHl);
  document.peHl = function () { clearTimeout(b.t); b.t = setTimeout(check, 200); }; document.addEventListener('selectionchange', document.peHl);
  b.onmousedown = function (e) { e.preventDefault(); };
  b.onclick = function () {
    if (!rg) return; var top = rg.commonAncestorContainer, list = [], tw, n;
    if (top.nodeType === 3) list = [top]; else { tw = document.createTreeWalker(top, NodeFilter.SHOW_TEXT); while ((n = tw.nextNode())) if (rg.intersectsNode(n) && n.nodeValue.trim()) list.push(n); }
    list.forEach(function (t) {
      var from = t === rg.startContainer ? rg.startOffset : 0, to = t === rg.endContainer ? rg.endOffset : t.nodeValue.length; if (to <= from) return;
      var x = document.createRange(); x.setStart(t, from); x.setEnd(t, to); var m = document.createElement('mark'); x.surroundContents(m);
    });
    rg = null; window.getSelection().removeAllRanges(); b.classList.add('pm-hide');
  };
  root.addEventListener('click', function (e) { if (e.target.tagName !== 'MARK' || !window.getSelection().isCollapsed) return; var m = e.target, pa = m.parentNode; while (m.firstChild) pa.insertBefore(m.firstChild, m); pa.removeChild(m); pa.normalize(); });
}
function finishR(m) { stopTimer(); S.done.R = 1; home(m); save(); }

/* ---------- Writing ---------- */
var COLS = ['#1A56DB', '#D97706', '#0F766E', '#BE185D', '#475569', '#7C3AED'], DASH = ['', '8 4', '2 4', '12 4 2 4', '4 2', ''];
function legend(names, dash) { return '<ul class="pm-leg">' + names.map(function (n, k) { return '<li><svg width="26" height="12" aria-hidden="true">' + (dash ? '<line x1="0" x2="26" y1="6" y2="6" stroke="' + COLS[k] + '" stroke-width="3" stroke-dasharray="' + DASH[k] + '"/>' : '<rect width="14" height="12" fill="' + COLS[k] + '"/>') + '</svg>' + n + '</li>'; }).join('') + '</ul>'; }
function niceMax(m) { var st = [5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000, 10000]; for (var i = 0; i < st.length; i++) if (m <= st[i]) return st[i]; return Math.ceil(m / 10000) * 10000; }
function chartSVG(c) {
  var t = c.type || 'bar', head = c.title ? '<h4>' + c.title + (c.unit && c.title.indexOf(c.unit) < 0 ? ' (' + c.unit + ')' : '') + '</h4>' : '';
  if (t === 'table') return '<div class="pm-chart">' + head + '<div class="pm-scroll"><table class="pe-data"><tr>' + c.cols.map(function (x) { return '<th>' + x + '</th>'; }).join('') + '</tr>' + c.rows.map(function (r) { return '<tr>' + r.map(function (x, i) { return i ? '<td>' + x + '</td>' : '<th>' + x + '</th>'; }).join('') + '</tr>'; }).join('') + '</table></div></div>';
  if (t === 'process') return '<div class="pm-chart">' + head + '<ol class="pm-proc">' + c.steps.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ol></div>';
  if (t === 'pie') return '<div class="pm-chart">' + head + '<div class="pm-pies">' + c.pies.map(function (p) {
    var at = -Math.PI / 2, s = '<svg viewBox="0 0 200 200" role="img" aria-label="' + p.title + ': ' + p.slices.map(function (x) { return x[0] + ' ' + x[1] + '%'; }).join(', ') + '">';
    p.slices.forEach(function (x, k) {
      var e = at + x[1] / 100 * 2 * Math.PI, mid = (at + e) / 2, pt = function (a, r) { return (100 + r * Math.cos(a)).toFixed(1) + ' ' + (100 + r * Math.sin(a)).toFixed(1); };
      s += '<path d="M100 100 L' + pt(at, 95) + ' A95 95 0 ' + (x[1] > 50 ? 1 : 0) + ' 1 ' + pt(e, 95) + 'Z" fill="' + COLS[k % 6] + '" stroke="#fff" stroke-width="2"/>'; var lp = pt(mid, x[1] < 7 ? 80 : 62).split(' ');
      s += '<text x="' + lp[0] + '" y="' + (+lp[1] + 5) + '" text-anchor="middle" font-size="' + (x[1] < 7 ? 11 : 14) + '" font-weight="700" fill="#fff">' + x[1] + '%</text>'; at = e;
    });
    return '<figure><figcaption>' + p.title + '</figcaption>' + s + '</svg></figure>';
  }).join('') + '</div>' + legend(c.pies[0].slices.map(function (x) { return x[0]; })) + '</div>';
  var X = c.x || c.years, all = []; c.series.forEach(function (x) { all = all.concat(x[1]); });
  var mx = c.max || niceMax(Math.max.apply(null, all)), W = 520, H = 280, L = 52, top = 14, y = function (v) { return H - (H - top) * v / mx; }, gw = (W - L - 8) / X.length;
  var s = '<svg viewBox="0 0 ' + W + ' ' + (H + 30) + '" role="img" aria-label="' + c.title + '">';
  for (var i = 0; i <= 5; i++) { var v = mx * i / 5; s += '<line x1="' + L + '" x2="' + W + '" y1="' + y(v) + '" y2="' + y(v) + '" stroke="' + (i ? '#E2E8F0' : '#64748B') + '"/><text x="' + (L - 6) + '" y="' + (y(v) + 5) + '" font-size="16" fill="#334155" text-anchor="end">' + Math.round(v * 10) / 10 + '</text>'; }
  X.forEach(function (n, i) { s += '<text x="' + (L + gw * (i + 0.5)) + '" y="' + (H + 22) + '" font-size="16" fill="#334155" text-anchor="middle">' + n + '</text>'; });
  if (t === 'line') c.series.forEach(function (se, k) {
    var pts = se[1].map(function (v, i) { return (L + gw * (i + 0.5)).toFixed(1) + ',' + y(v).toFixed(1); });
    s += '<polyline points="' + pts.join(' ') + '" fill="none" stroke="' + COLS[k] + '" stroke-width="3" stroke-dasharray="' + DASH[k] + '"/>' + pts.map(function (q) { q = q.split(','); return '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="4" fill="' + COLS[k] + '"/>'; }).join('');
  });
  else { var bw = Math.min(34, gw * 0.8 / c.series.length); X.forEach(function (n, i) { var x0 = L + gw * (i + 0.5) - bw * c.series.length / 2; c.series.forEach(function (se, k) { var v = se[1][i]; s += '<rect x="' + (x0 + k * bw + 1) + '" y="' + y(v) + '" width="' + (bw - 2) + '" height="' + (H - y(v)) + '" fill="' + COLS[k] + '"/>'; }); }); }
  return '<div class="pm-chart">' + head + s + '</svg>' + legend(c.series.map(function (x) { return x[0]; }), t === 'line') + '</div>';
}
function chartText(c) {
  if (!c) return ''; var t = c.type || 'bar', X = c.x || c.years;
  return '\n\nData shown to the candidate (' + t + '): ' + (c.title || '') + (c.unit ? ' in ' + c.unit : '') + '. ' + (t === 'table' ? [c.cols].concat(c.rows).map(function (r) { return r.join(' | '); }).join('; ') : t === 'process' ? c.steps.map(function (x, i) { return (i + 1) + '. ' + x; }).join(' ') : t === 'pie' ? c.pies.map(function (p) { return p.title + ': ' + p.slices.map(function (x) { return x[0] + ' ' + x[1] + '%'; }).join(', '); }).join('; ') : c.series.map(function (x) { return x[0] + ': ' + x[1].map(function (v, i) { return X[i] + '=' + v; }).join(', '); }).join('; '));
}
function wc(t) { return (t.trim().match(/\S+/g) || []).length; }
function writing() {
  S.sec = 'W'; save(); secEl.textContent = 'Writing'; nav.classList.add('pm-hide');
  var W = S.module === 'A' ? T.writing.academic : T.writing.gt, cur = 't1';
  screen('<div class="pm-tabs"><button type="button" data-t="t1" class="on">Task 1</button><button type="button" data-t="t2">Task 2</button></div><div class="pm-wr"><div class="pm-pass" id="wp"></div><div><textarea class="pm-ta" id="wta" spellcheck="false" autocomplete="off" autocorrect="off" autocapitalize="off" aria-label="Your answer"></textarea><div class="pm-wc" id="wwc"></div></div></div><p class="pm-note">Spell-check is turned off, as in the real computer-delivered test. You can move your own text with copy and paste, but you cannot paste text from outside. Spend about 20 minutes on Task 1 and 40 minutes on Task 2.</p><div class="pm-row"><button class="pm-btn ghost" id="wfin">Submit Writing</button><button type="button" class="pm-link" id="wout">Save and go to the menu</button></div>');
  var ta = $('#wta');
  function show(t) {
    cur = t; [].forEach.call(document.querySelectorAll('.pm-tabs button'), function (b) { b.classList.toggle('on', b.getAttribute('data-t') === t); });
    $('#wp').innerHTML = '<h3>Writing ' + (t === 't1' ? 'Task 1' : 'Task 2') + '</h3><p class="pm-note">You should spend about ' + (t === 't1' ? '20' : '40') + ' minutes on this task.</p><div>' + W[t].prompt + '</div>' + (W[t].chart ? '<div style="margin-top:12px">' + chartSVG(W[t].chart) + '</div>' : '');
    ta.value = S.writing[t]; upd();
  }
  function upd() { var n = wc(ta.value), min = cur === 't1' ? 150 : 250; $('#wwc').textContent = 'Words: ' + n + (n < min ? '  (at least ' + min + ' needed)' : ''); }
  ta.oninput = function () { S.writing[cur] = ta.value; upd(); save(); };
  var own = '';
  ta.oncopy = ta.oncut = function () { own = ta.value.slice(ta.selectionStart, ta.selectionEnd); };
  ta.onpaste = function (e) { var t = e.clipboardData ? e.clipboardData.getData('text') : ''; if (!own || t.replace(/\r/g, '') !== own) e.preventDefault(); };
  main.querySelector('.pm-tabs').onclick = function (e) { var t = e.target.getAttribute('data-t'); if (t) show(t); };
  $('#wfin').onclick = function () { if (confirm('Submit your Writing? You cannot come back.')) finishW(); };
  $('#wout').onclick = leave;
  show('t1'); startTimer('W', 3600, function () { finishW(UP); });
}
function finishW(m) { stopTimer(); S.done.W = 1; home(m); save(); }

/* ---------- Speaking ---------- */
var recs = [];
var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
function record(maxSec, label, q) {
  return new Promise(function (res) {
    exState('Listening to you');
    var box = $('#srec'), tx = '', rec = null, mr = null, chunks = [], noMic = false, stream = null, left = maxSec, done = false, iv;
    var ac = null, meter = null, t0 = Date.now(), speakMs = 0, started = false, timeUp = false, silent = 0, pauses = 0, longest = 0, floor = null, lastVoice = 0;
    box.className = 'pm-rec'; box.innerHTML = '<span class="pm-audio" style="margin:0;background:none;border:0;padding:0"><span class="dot"></span></span><b>Recording: ' + label + '</b><span id="sleft"></span><button class="pm-btn ghost" id="snext" style="min-height:40px">I have finished</button><div class="pm-tr" id="stx" style="flex-basis:100%">(Your words will appear here as you speak.)</div>';
    function fin() {
      if (done) return; done = true; clearInterval(iv);
      try { rec && rec.stop(); } catch (e) {}       var got = new Promise(function (ok) { if (!mr || mr.state === 'inactive') return ok(null); mr.onstop = function () { ok(chunks.length ? new Blob(chunks, { type: mr.mimeType || chunks[0].type }) : null); }; setTimeout(function () { ok(null); }, 1500); try { mr.stop(); } catch (e) { ok(null); } });
      clearInterval(meter); try { ac && ac.close(); } catch (e) {}
      box.className = 'pm-rec off'; box.innerHTML = '<span class="pm-note">Saving your answer\u2026</span>';
      var m = ac ? { speak: Math.round(speakMs / 1000), span: Math.round((lastVoice || Date.now()) - t0) / 1000 | 0, pauses: pauses, longest: Math.round(longest / 100) / 10 } : null;
      Promise.all([got, wait(400)]).then(function (a) {
        if (stream) stream.getTracks().forEach(function (t) { t.stop(); });
        if (a[0]) recs.push({ part: label.split(' (')[0], q: q, blob: a[0] });
        box.innerHTML = '<span class="pm-note">' + (a[0] ? 'Answer recorded.' : tx.trim() ? 'Answer saved as text only.' : 'No answer was recorded.') + '</span>';
        res({ text: tx.trim(), m: m, timeUp: timeUp });
      });
    }
    $('#snext').onclick = fin;
    iv = setInterval(function () { left--; var el = $('#sleft'); if (el) el.textContent = ' ' + Math.floor(left / 60) + ':' + ('0' + left % 60).slice(-2); if (left <= 0) { timeUp = true; fin(); } }, 1000);
    if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) navigator.mediaDevices.getUserMedia({ audio: true }).then(function (s) {
      stream = s; try { mr = new MediaRecorder(s); mr.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); }; mr.start(1000); } catch (e) {}
      try {
        ac = new (window.AudioContext || window.webkitAudioContext)(); var an = ac.createAnalyser(); an.fftSize = 1024; ac.createMediaStreamSource(s).connect(an); var buf = new Float32Array(an.fftSize);
        meter = setInterval(function () {
          an.getFloatTimeDomainData(buf); var sum = 0; for (var i = 0; i < buf.length; i++) sum += buf[i] * buf[i]; var rms = Math.sqrt(sum / buf.length);
          if (floor === null || rms < floor) floor = rms; else floor += (rms - floor) * 0.004;
          if (rms > Math.max(0.012, floor * 3)) { speakMs += 100; if (started && silent >= 1500) { pauses++; longest = Math.max(longest, silent); } silent = 0; started = true; lastVoice = Date.now(); }
          else if (started) silent += 100;
        }, 100);
      } catch (e) {}
    }).catch(function () { noMic = true; var el = $('#stx'); if (el) el.textContent = 'Your microphone is blocked, so nothing is being recorded. Allow the microphone for this site in your browser settings, then redo this section.'; });
    if (Rec) {
      var finalTx = '';
      rec = new Rec(); rec.lang = 'en-IN'; rec.continuous = true; rec.interimResults = true;
      rec.onresult = function (e) { var interim = ''; for (var i = e.resultIndex; i < e.results.length; i++) { if (e.results[i].isFinal) finalTx += e.results[i][0].transcript + ' '; else interim += e.results[i][0].transcript; } tx = finalTx + interim; var el = $('#stx'); if (el) el.textContent = tx; };
      rec.onend = function () { if (!done) try { rec.start(); } catch (e) {} };
      try { rec.start(); } catch (e) {}
    } else { $('#stx').textContent = 'This browser cannot turn speech into text, so there will be no AI band for Speaking. Your voice is still being recorded and you can play it back at the end. Google Chrome gives you both.'; }
  });
}
function speaking() {
  S.sec = 'S'; save(); secEl.textContent = 'Speaking'; nav.classList.add('pm-hide'); stopTimer(); stopAudio = false; S.speak = [];
  var SP = T.speaking;
  recs = [];
  var hideQ = !!T.video, moved = 0;
  screen('<div class="pm-card"><h2 id="sh">Speaking test</h2>' + stage() + '<p id="sq">The examiner will ask you questions. Answer out loud, as you would in the real test.' + (hideQ ? ' When your time is up, she moves on to the next question.' : '') + ' Allow microphone access when your browser asks.</p>' + (hideQ ? '<button type="button" class="pm-link pm-hide" id="sqt" aria-expanded="false">Show the question</button>' : '') + '<div id="scue"></div><div id="srec" class="pm-rec off"><span class="pm-note">Waiting for the examiner\u2026</span></div><div class="pm-row"><button class="pm-btn" id="sstart">Start Speaking test</button></div></div>');
  function showQ(t) { var e = $('#sq'), b = $('#sqt'); e.textContent = t; if (b) { b.classList.remove('pm-hide'); e.classList.toggle('pm-hide', hideQ); } }
  if ($('#sqt')) $('#sqt').onclick = function () { hideQ = !hideQ; this.textContent = hideQ ? 'Show the question' : 'Hide the question'; this.setAttribute('aria-expanded', String(!hideQ)); $('#sq').classList.toggle('pm-hide', hideQ); };
  function info(t) { var b = $('#sqt'); $('#sq').textContent = t; $('#sq').classList.toggle('pm-hide', !t); if (b) b.classList.add('pm-hide'); }
  if (T.video) { fetchVid(CL.x0); fetchVid(CL.x1(0)); }
  $('#sstart').onclick = async function () {
    this.remove(); unlockAudio();
    var order = [CL.x0].concat(SP.part1.map(function (q, i) { return CL.x1(i); }), [CL.card, CL.go, CL.follow, CL.x3], SP.part3.map(function (q, i) { return CL.q3(i); }), [CL.bye]);
    function ahead(n) { var i = order.indexOf(n); if (CL.next) fetchVid(CL.next); order.slice(i + 1, i + 3).forEach(function (x) { if (x) fetchVid(x); }); }
    function hear() { $('#srec').className = 'pm-rec off'; $('#srec').innerHTML = '<span class="pm-note">Listen to the examiner\u2026</span>'; }
    async function ex(n, t) { hear(); ahead(n); await speakEx(n, t); }
    async function ask(part, q, sec, clip, last) {
      $('#sh').textContent = part; showQ(q); await ex(clip, q); var t = await record(sec, part, q); S.speak.push({ part: part, q: q, a: t.text, m: t.m }); save();
      if (t.timeUp && !last && CL.next && moved++ % 2 === 0) await ex(CL.next, 'Thank you. Let\u2019s move on.');
    }
    info(''); await ex(CL.x0, T.full ? 'Good morning. I\u2019m Sarah, your AI examiner for this speaking test. In the first part, I\u2019d like to ask you some questions about yourself.' : 'Good morning. My name is Sarah, and I will be your examiner today. In the first part, I would like to ask you some questions about yourself.');
    for (var i = 0; i < SP.part1.length; i++) await ask('Part 1', SP.part1[i], T.full ? 30 : 40, CL.x1(i));
    $('#sh').textContent = 'Part 2'; info('You will have one minute to prepare. You can make notes. Then talk for one to two minutes.');
    $('#scue').innerHTML = '<div class="pm-cue"><b>' + SP.part2.card + '</b><p>You should say:</p><ul>' + SP.part2.points.map(function (p) { return '<li>' + p + '</li>'; }).join('') + '</ul><p>' + SP.part2.last + '</p><textarea class="pm-ta" style="min-height:110px" placeholder="Your notes (1 minute)"></textarea></div>';
    await ex(CL.card, 'Now I am going to give you a topic, and I would like you to talk about it for one to two minutes. You have one minute to think about what you are going to say. ' + SP.part2.card);
    var p = 60; $('#srec').className = 'pm-rec off'; $('#srec').innerHTML = '<b>Preparation time: <span id="prep">1:00</span></b>';
    await new Promise(function (r) { var iv = setInterval(function () { p--; var el = $('#prep'); if (el) el.textContent = '0:' + ('0' + p).slice(-2); if (p <= 0) { clearInterval(iv); r(); } }, 1000); });
    await ex(CL.go, 'All right. Remember you have one to two minutes. Please start speaking now.');
    var t2 = await record(120, 'Part 2 (up to 2 minutes)', SP.part2.card); S.speak.push({ part: 'Part 2', q: SP.part2.card, a: t2.text, m: t2.m }); save();
    $('#scue').innerHTML = '';
    if (SP.part2.follow) await ask('Part 2 follow-up', SP.part2.follow, 25, CL.follow, true);
    $('#sh').textContent = 'Part 3'; info('');
    await ex(CL.x3, 'Thank you. We have been talking about ' + (SP.topic || 'this topic') + '. I would like to discuss this topic with you a little more.');
    for (var j = 0; j < SP.part3.length; j++) await ask('Part 3', SP.part3[j], 60, CL.q3(j), j === SP.part3.length - 1);
    info(''); await ex(CL.bye, 'Thank you. That is the end of the speaking test.');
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
/* each answer is marked once: the result is kept with a fingerprint of the answer, so opening the results page again does not send it a second time */
var AI = {};
function print(t) { var h = 5381; for (var i = 0; i < t.length; i++) h = (h * 33 ^ t.charCodeAt(i)) >>> 0; return h.toString(36) + t.length; }
function aiScore(kind, prompt, text, metrics) {
  var id = kind + print(S.module + '|' + text), kept = S.ai && S.ai[kind];
  if (kept && kept.id === id) return Promise.resolve(kept.r);
  if (!AI[id]) AI[id] = askAI(kind, prompt, text, metrics).then(function (r) { S.ai = S.ai || {}; S.ai[kind] = { id: id, r: r }; save(); return r; }, function (e) { delete AI[id]; throw e; });
  return AI[id];
}
function askAI(kind, prompt, text, metrics) {
  return fetch('/api/ielts-score', { method: 'POST', headers: { 'Content-Type': 'application/json', 'x-pe-key': window.PE_KEY || '' }, body: JSON.stringify({ kind: kind, test: T.id, module: S.module, prompt: prompt.replace(/<[^>]+>/g, ' '), text: text, metrics: metrics || '' }) })
    .then(function (r) { if (!r.ok) throw new Error('score ' + r.status); return r.json(); });
}

/* ---------- Results ---------- */
function results() {
  stopTimer(); nav.classList.add('pm-hide'); secEl.textContent = 'Your results';
  var La = {}, Ra = S.module === 'A' ? T.readingA.answers : T.readingG.answers;
  T.listening.parts.forEach(function (p) { for (var k in p.answers) La[k] = p.answers[k]; });
  var LG = [], LE = {}, RP = S.module === 'A' ? T.readingA : T.readingG, RG = [], RE = RP.explain || {};
  T.listening.parts.forEach(function (p) { LG = LG.concat(p.groups); for (var k in p.explain || {}) LE[k] = p.explain[k]; });
  RP.passages.forEach(function (p) { RG = RG.concat(p.groups); });
  function mark(store, key, groups, why) {
    var c = 0, rows = '', by = {};
    groups.forEach(function (g) {
      var name = g.type === 'tfng' ? (g.yn ? 'yn' : 'tf') : g.type, set = g.type === 'multi' ? [key[g.from], key[g.to]] : null; by[name] = by[name] || [0, 0];
      for (var n = g.from; n <= g.to; n++) {
        var given = store[n] || '', ok = set ? set.indexOf(given) >= 0 && (n === g.from || given !== store[g.from]) : isRight(given, key[n]);
        by[name][1]++; if (ok) { c++; by[name][0]++; }
        rows += '<tr><td>' + n + '</td><td>' + esc(given || '\u2014') + '</td><td>' + esc(set ? set.join(', ') : [].concat(key[n])[0]) + '</td><td class="' + (ok ? 'ok">\u2713' : 'no">\u2717') + '</td></tr>' + (why[n] ? '<tr class="pm-why"><td></td><td colspan="3">' + why[n] + '</td></tr>' : '');
      }
    });
    return { c: c, rows: rows, by: by };
  }
  var l = mark(S.ans.L, La, LG, LE), r = mark(S.ans.R, Ra, RG, RE);
  var Lb = bandFrom(l.c, L_TAB), Rb = bandFrom(r.c, S.module === 'A' ? RA_TAB : RG_TAB);
  S.results.L = S.done.L ? Lb : null; S.results.R = S.done.R ? Rb : null; S.results.Lc = l.c; S.results.Rc = r.c; save();
  screen('<div class="pm-res"><div class="pm-card" style="max-width:none"><h1>Your estimated IELTS band scores</h1><p>' + esc(user.name) + ' \u00b7 ' + T.title + ' \u00b7 ' + (S.module === 'A' ? 'Academic' : 'General Training') + '</p>' +
    '<div class="pm-bands"><div class="pm-band"><b>' + (S.done.L ? Lb : '\u2014') + '</b><span>Listening<br>' + (S.done.L ? l.c + '/40' : 'Not taken') + '</span></div><div class="pm-band"><b>' + (S.done.R ? Rb : '\u2014') + '</b><span>Reading<br>' + (S.done.R ? r.c + '/40' : 'Not taken') + '</span></div><div class="pm-band"><b id="bw">' + (S.done.W ? '\u2026' : '\u2014') + '</b><span>Writing<br>' + (S.done.W ? 'AI estimate' : 'Not taken') + '</span></div><div class="pm-band"><b id="bs">' + (S.done.S ? '\u2026' : '\u2014') + '</b><span>Speaking<br>' + (S.done.S ? 'AI estimate' : 'Not taken') + '</span></div><div class="pm-band all"><b id="bo">\u2026</b><span>Overall band</span></div></div>' +
    '<p class="pm-note">Listening and Reading are marked against the answer key using typical IELTS band tables (the marks needed change a little from test to test). Writing and Speaking are estimated by AI against the official IELTS band descriptors, so treat those two as a guide. A trainer sees your work only if you send it.</p>' + (T.full ? '' : '<p class="pm-warn">This version is shorter than the real exam, so your Listening and Reading bands may be higher than on test day.</p>') +
    '<div class="pm-row"><a class="pm-btn green" id="wa" target="_blank" rel="noopener">Send my test to a trainer on WhatsApp</a><button class="pm-btn ghost" id="copy">Copy all my answers</button><button class="pm-btn ghost" id="again">Back to test menu</button></div><p class="pm-note" id="cpn" role="status">' + (S.done.W || S.done.S ? 'Marking your ' + [S.done.W ? 'Writing' : '', S.done.S ? 'Speaking' : ''].filter(Boolean).join(' and ') + '. This can take up to a minute.' : '') + '</p></div>' +
    breakdown() + recBox() +
    '<div id="wfb"></div><div id="sfb"></div>' +
    (S.done.L ? '<details class="pm-fb"><summary><b>Listening answers</b> (' + l.c + '/40)</summary><table class="pm-tbl"><tr><th>#</th><th>Your answer</th><th>Correct</th><th></th></tr>' + l.rows + '</table></details>' + scripts() : '') +
    (S.done.R ? '<details class="pm-fb"><summary><b>Reading answers</b> (' + r.c + '/40)</summary><table class="pm-tbl"><tr><th>#</th><th>Your answer</th><th>Correct</th><th></th></tr>' + r.rows + '</table></details>' + texts() : '') + '</div>');
  $('#again').onclick = home; bindRecs();
  [$('#wa'), $('#copy')].forEach(function (x) { x.classList.add('pm-hide'); });
  function breakdown() {
    var N = { gap: ['Fill in the blanks', 'Check spelling, plurals and the word limit. Predict the type of word before you listen or read.'], mcq: ['Multiple choice', 'Rule out each wrong option with words from the text, not from memory.'], multi: ['Choose two answers', 'Read all five options first, then look for two separate pieces of proof.'], tf: ['True / False / Not Given', 'False means the text says the opposite. Not Given means the text does not say.'], yn: ['Yes / No / Not Given', 'Decide what the writer believes, not what is generally true.'], headings: ['Matching headings', 'Match the main idea of the whole paragraph, not one repeated word.'], match: ['Matching', 'Underline the key idea in each item and look for the same idea in different words.'] };
    var out = []; [['L', 'Listening', l], ['R', 'Reading', r]].forEach(function (x) { if (S.done[x[0]]) for (var k in x[2].by) out.push([x[1], k, x[2].by[k][0], x[2].by[k][1]]); });
    if (!out.length) return ''; out.sort(function (a, b) { return a[2] / a[3] - b[2] / b[3]; });
    return '<div class="pm-fb"><h3>Where you lost marks</h3><p class="pm-note">Weakest question types first.</p><div class="pm-by">' + out.map(function (o) { return '<div><b>' + o[0] + ': ' + N[o[1]][0] + '</b><span>' + o[2] + '/' + o[3] + '</span><i><u style="width:' + Math.round(o[2] / o[3] * 100) + '%"></u></i>' + (o[2] / o[3] < 0.7 ? '<p>' + N[o[1]][1] + '</p>' : '') + '</div>'; }).join('') + '</div></div>';
  }
  function scripts() {
    return '<details class="pm-fb"><summary><b>Listening transcripts and recordings</b></summary>' + T.listening.parts.map(function (p, i) {
      var two = {}; p.script.forEach(function (x) { two[x[0]] = 1; }); two = Object.keys(two).length > 1;
      return '<h4>' + p.title + '</h4>' + (T.audio ? (p.split ? ['a', 'b'] : ['a']).map(function (h) { return '<audio controls preload="none" src="' + T.audio + CL.part(i + 1, h) + '.mp3"></audio>'; }).join('') : '') + p.script.map(function (x) { return '<p>' + (two ? '<b>' + (x[0] === 'F' ? 'Woman' : 'Man') + ':</b> ' : '') + x[1] + '</p>'; }).join('');
    }).join('') + '</details>';
  }
  function texts() { return '<details class="pm-fb"><summary><b>Reading texts</b></summary>' + RP.passages.map(function (p) { return '<h4>' + p.title + ': ' + p.heading + '</h4>' + p.text; }).join('') + '</details>'; }
  function recBox() {
    if (!S.done.S) return '';
    if (!recs.length) return '<div class="pm-fb"><h3>Your Speaking recordings</h3><p class="pm-note">There are no recordings to play. They are kept only until you close or reload this page, or your microphone was blocked.</p></div>';
    return '<div class="pm-fb"><h3>Your Speaking recordings</h3><p>Listen to yourself, or send them to a trainer. They are only on this device and are deleted when you close or reload this page.</p><div class="pm-row" style="margin:0 0 12px"><button class="pm-btn" id="rshare">Share or save my recordings</button></div>' + recs.map(function (x, i) { return '<div class="pm-play"><p><b>' + x.part + '</b> ' + esc(x.q || '') + '</p><audio controls preload="metadata" data-rec="' + i + '"></audio></div>'; }).join('') + '</div>';
  }
  function bindRecs() {
    [].forEach.call(document.querySelectorAll('[data-rec]'), function (a) { a.src = URL.createObjectURL(recs[+a.getAttribute('data-rec')].blob); });
    var b = $('#rshare'); if (!b) return;
    b.onclick = function () {
      var fs = recs.map(function (x, i) { var t = x.blob.type || 'audio/webm', ext = /mp4|m4a|aac/.test(t) ? 'm4a' : /ogg/.test(t) ? 'ogg' : 'webm'; return new File([x.blob], 'speaking-' + ('0' + (i + 1)).slice(-2) + '-' + x.part.toLowerCase().replace(/[^a-z0-9]+/g, '-') + '.' + ext, { type: t.split(';')[0] }); });
      function dl() { fs.forEach(function (f, i) { setTimeout(function () { var a = document.createElement('a'); a.href = URL.createObjectURL(f); a.download = f.name; document.body.appendChild(a); a.click(); a.remove(); }, i * 700); }); }
      if (navigator.canShare && navigator.canShare({ files: fs })) navigator.share({ files: fs, title: T.title + ' speaking' }).catch(function (e) { if (e.name !== 'AbortError') dl(); }); else dl();
    };
  }
  var W = S.module === 'A' ? T.writing.academic : T.writing.gt;
  function crit(o) { return '<div class="pm-crit">' + Object.keys(o.criteria).map(function (k) { return '<span>' + esc(k) + '</span><b>' + o.criteria[k] + '</b>'; }).join('') + '</div><ul>' + (o.feedback || []).map(function (f) { return '<li>' + esc(f) + '</li>'; }).join('') + '</ul>'; }
  var wP = S.done.W && (S.writing.t1 || S.writing.t2) ? Promise.all([aiScore('writing_task1', W.t1.prompt + chartText(W.t1.chart), S.writing.t1 || ''), aiScore('writing_task2', W.t2.prompt, S.writing.t2 || '')]).then(function (a) {
    var wb = Math.floor(((a[0].band + 2 * a[1].band) / 3) * 2) / 2; S.results.W = wb; save();
    $('#bw').textContent = wb;
    $('#wfb').innerHTML = '<div class="pm-fb"><h3>Writing Task 1: band ' + a[0].band + '</h3>' + crit(a[0]) + '</div><div class="pm-fb"><h3>Writing Task 2: band ' + a[1].band + '</h3>' + crit(a[1]) + '</div>';
  }) : Promise.reject();
  var sTx = S.speak.map(function (x) { return x.part + ' \u2013 Q: ' + x.q + '\nA: ' + (x.a || '(no transcript)') + (x.m ? '\n[speaking time ' + x.m.speak + 's, pauses over 1.5s: ' + x.m.pauses + ', longest pause ' + x.m.longest + 's]' : ''); }).join('\n\n');
  var fl = fluency();
  var sP = S.done.S && S.speak.some(function (x) { return x.a; }) ? aiScore('speaking', 'IELTS Speaking test, parts 1 to 3', sTx, fl.txt).then(function (a) {
    S.results.S = a.band; save(); $('#bs').textContent = a.band;
    $('#sfb').innerHTML = '<div class="pm-fb"><h3>Speaking: band ' + a.band + '</h3>' + crit(a) + fl.html + '<p class="pm-note">The AI read a transcript and did not hear you, so the Pronunciation band is only a rough guess. For a real check, send your recordings to a trainer.</p></div>';
  }) : Promise.reject();
  Promise.allSettled([wP, sP]).then(function () {
    var b = [S.results.L, S.results.R, S.results.W, S.results.S].filter(function (x) { return x != null; });
    var all = b.length === 4 ? roundOverall((b[0] + b[1] + b[2] + b[3]) / 4) : (Object.keys(S.done).length < 4 ? 'Full test only' : '\u2014');
    var sum = 'Mock ' + T.id + ' (' + (S.module === 'A' ? 'Academic' : 'GT') + '): L ' + (S.results.L != null ? S.results.L : '-') + ' R ' + (S.results.R != null ? S.results.R : '-') + ' W ' + (S.results.W != null ? S.results.W : '-') + ' S ' + (S.results.S != null ? S.results.S : '-') + ' Overall ' + all;
    if (S.results.sent !== sum) { track('done', sum); S.results.sent = sum; save(); }
    if (!$('#bo')) return; /* the visitor has left the results page */
    $('#bo').textContent = all; $('#cpn').textContent = '';
    [$('#wa'), $('#copy')].forEach(function (x) { x.classList.remove('pm-hide'); });
    if (S.done.W && S.results.W == null) { $('#bw').textContent = '\u2014'; $('#wfb').innerHTML = '<div class="pm-fb"><h3>Writing was not marked</h3><p>' + (S.writing.t1 || S.writing.t2 ? 'Automatic marking is not available right now. Your answers are saved on this device: open this page again later, or send them to a trainer on WhatsApp.' : 'You submitted Writing without an answer.') + '</p></div>'; }
    if (S.done.S && S.results.S == null) { $('#bs').textContent = '\u2014'; $('#sfb').innerHTML = '<div class="pm-fb"><h3>Speaking was not marked</h3><p>' + (S.speak.some(function (x) { return x.a; }) ? 'Automatic marking is not available right now. Please open this page again later.' : 'We could not turn your speech into text, so there is no AI band. Use Google Chrome and allow the microphone, or send your recordings to a trainer.') + '</p></div>'; }
    var head = 'Hi PrepEve! I ' + (Object.keys(S.done).length < 4 ? 'practised part of ' : 'finished ') + T.title + '.\n' + sum, sp = S.done.S && S.speak.some(function (x) { return x.a; }) ? S.speak.map(function (x) { return x.part + ' Q: ' + x.q + '\nA: ' + (x.a || '(no transcript)'); }).join('\n') : '';
    var full = head + (S.done.W ? '\n\nWriting Task 1:\n' + (S.writing.t1 || '') + '\n\nWriting Task 2:\n' + (S.writing.t2 || '') : '') + (sp ? '\n\nSpeaking transcript:\n' + sp : '');
    var msg = full.length <= 3500 ? full : head + (S.done.W ? '\n\nWriting Task 1:\n' + (S.writing.t1 || '').slice(0, 1000) + '\n\nWriting Task 2:\n' + (S.writing.t2 || '').slice(0, 1400) : '') + (sp ? '\n\nSpeaking transcript:\n' + sp.slice(0, 900) : '') + '\n\n(Shortened. I can paste my full answers.)';
    $('#copy').onclick = function () { navigator.clipboard.writeText(full).then(function () { $('#cpn').textContent = 'Copied. Paste it into WhatsApp or an email.'; }, function () { $('#cpn').textContent = 'Your browser blocked copying.'; }); };
    /* the answers go into the link only when it is tapped, so analytics never sees them */
    $('#wa').href = 'https://wa.me/919877714284';
    $('#wa').onclick = function (e) { e.preventDefault(); window.open(WA + encodeURIComponent(msg), '_blank', 'noopener'); };
  });
}

/* ---------- lead tracking ---------- */
function track(stage, sum) {
  if (PRIV) return;
  if (typeof window.gtag === 'function') window.gtag('event', stage === 'start' ? 'mock_test_start' : 'mock_test_complete', { test_id: T.id });
  /* the sign-up page has already saved the lead, so only the result adds a row */
  if (stage === 'start' || !user.phone) return;
  var band = sum;
  var url = SHEET + '?name=' + encodeURIComponent(user.name) + '&phone=' + encodeURIComponent(user.phone) + '&band=' + encodeURIComponent(band) + '&source=' + encodeURIComponent('mock-test-' + T.id) + '&t=' + Date.now();
  try { fetch(url, { method: 'GET', mode: 'no-cors', keepalive: true }).catch(function () {}); } catch (e) {}
}

window.addEventListener('beforeunload', function (e) { if (S.sec && !S.done[S.sec]) { e.preventDefault(); e.returnValue = ''; } });
if (S.sec === 'L' && !S.done.L && S.left.Lr > 0) { secEl.textContent = 'Listening'; curParts = T.listening.parts; listeningScreen(); listeningCheck(); } else if (S.sec === 'R' && !S.done.R) reading(); else if (S.sec === 'W' && !S.done.W) writing(); else home();
});
