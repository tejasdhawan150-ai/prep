/* Sign-up step for the free mock test: checks the name and number, saves the lead, then opens the test. */
(function () {
'use strict';
var SHEET = 'https://script.google.com/macros/s/AKfycbxV6D1QlPWjlPg7QNH4RBQb3PoyisOElpEaKW_mbFkVkyeBfIJKPi7eiGfO42jUSTYLzg/exec';
var X = document.getElementById('gate').getAttribute('data-exam') || 'ielts', NAMES = { ielts: 'IELTS', pte: 'PTE', celpip: 'CELPIP', french: 'French' }, MAX = X === 'ielts' ? 1 : 3;
var num = Math.max(1, Math.min(MAX, parseInt((/[?&]t=(\d+)/.exec(location.search) || [])[1], 10) || 1)), TEST = '/' + X + '-mock-test/test-' + num;
  /* [code, flag, name, calling code, example number, national number pattern (without the leading 0)] */
  var C = [
    ['IN', '🇮🇳', 'India', '91', '98765 43210', /^[6-9]\d{9}$/],
    ['CA', '🇨🇦', 'Canada', '1', '416 555 0123', /^[2-9]\d{2}[2-9]\d{6}$/],
    ['US', '🇺🇸', 'USA', '1', '415 555 0123', /^[2-9]\d{2}[2-9]\d{6}$/],
    ['AE', '🇦🇪', 'UAE', '971', '50 123 4567', /^(5\d{8}|[2-46-79]\d{7})$/],
    ['AU', '🇦🇺', 'Australia', '61', '412 345 678', /^[2-478]\d{8}$/],
    ['GB', '🇬🇧', 'UK', '44', '7400 123456', /^\d{9,10}$/],
    ['NZ', '🇳🇿', 'New Zealand', '64', '21 123 4567', /^\d{8,10}$/],
    ['SA', '🇸🇦', 'Saudi Arabia', '966', '50 123 4567', /^5\d{8}$/],
    ['QA', '🇶🇦', 'Qatar', '974', '3312 3456', /^\d{8}$/],
    ['KW', '🇰🇼', 'Kuwait', '965', '5012 3456', /^\d{8}$/],
    ['OM', '🇴🇲', 'Oman', '968', '9212 3456', /^\d{8}$/],
    ['BH', '🇧🇭', 'Bahrain', '973', '3600 1234', /^\d{8}$/],
    ['SG', '🇸🇬', 'Singapore', '65', '8123 4567', /^\d{8}$/],
    ['NP', '🇳🇵', 'Nepal', '977', '984 1234567', /^9\d{9}$/],
    ['BD', '🇧🇩', 'Bangladesh', '880', '1812 345678', /^1\d{9}$/],
    ['LK', '🇱🇰', 'Sri Lanka', '94', '71 234 5678', /^7\d{8}$/],
    ['IE', '🇮🇪', 'Ireland', '353', '85 123 4567', /^\d{9}$/],
    ['XX', '🌐', 'Other country', '', '+ country code and number', null]
  ];
  function find(code) { for (var i = 0; i < C.length; i++) if (C[i][0] === code) return C[i]; return null; }
  function byPrefix(d) { var best = null; for (var i = 0; i < C.length; i++) { var c = C[i]; if (c[3] && d.indexOf(c[3]) === 0 && (!best || c[3].length > best[3].length)) best = c; } return best; }
  /* A full number with its country code: 8 to 15 digits, in the right format for countries in the list. */
  function okFull(d) { if (!/^[1-9]\d{7,14}$/.test(d)) return false; var c = byPrefix(d); return c ? c[5].test(d.slice(c[3].length)) : true; }
  /* Returns the number as digits with the country code (e.g. 919876543210), or '' if it isn't valid. */
  function norm(raw, code) {
    raw = String(raw || '');
    raw = raw.replace(/\(0\)/g, '');
    var d = raw.replace(/\D/g, '');
    if (/^\s*(\+|00)/.test(raw)) { if (/^\s*00/.test(raw)) d = d.slice(2); var z = byPrefix(d); if (z && d.charAt(z[3].length) === '0') d = z[3] + d.slice(z[3].length).replace(/^0+/, ''); return okFull(d) ? d : ''; }
    var c = find(code);
    if (!c || !c[3]) return okFull(d) ? d : '';
    var n = d.replace(/^0+/, '');
    if (c[5].test(n)) return c[3] + n;
    if (n.indexOf(c[3]) === 0 && okFull(n)) return n;
    return '';
  }
  /* Starting country: from the phone's time zone, else the page's default (data-cc), else India. */
  function detect(box) {
    var tz = '';
    try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    var m = { 'Asia/Kolkata': 'IN', 'Asia/Calcutta': 'IN', 'Asia/Dubai': 'AE', 'Asia/Riyadh': 'SA', 'Asia/Qatar': 'QA', 'Asia/Kuwait': 'KW', 'Asia/Muscat': 'OM', 'Asia/Bahrain': 'BH', 'Asia/Singapore': 'SG', 'Asia/Kathmandu': 'NP', 'Asia/Katmandu': 'NP', 'Asia/Dhaka': 'BD', 'Asia/Colombo': 'LK', 'Europe/London': 'GB', 'Europe/Belfast': 'GB', 'Europe/Dublin': 'IE', 'Pacific/Auckland': 'NZ', 'Pacific/Honolulu': 'US' };
    if (m[tz]) return m[tz];
    if (/^Australia\//.test(tz)) return 'AU';
    if (/^(Canada\/|America\/(Toronto|Vancouver|Edmonton|Winnipeg|Halifax|St_Johns|Regina|Moncton|Montreal|Whitehorse|Yellowknife|Iqaluit|Glace_Bay|Goose_Bay|Swift_Current|Dawson_Creek|Dawson|Fort_Nelson|Creston|Atikokan|Coral_Harbour|Rankin_Inlet|Cambridge_Bay|Inuvik|Nipigon|Thunder_Bay|Rainy_River|Pangnirtung|Resolute|Blanc-Sablon)$)/.test(tz)) return 'CA';
    if (/^(US\/|America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Juneau|Sitka|Metlakatla|Yakutat|Nome|Adak|Boise|Detroit|Menominee|Indianapolis|Louisville|Indiana\/|Kentucky\/|North_Dakota\/))/.test(tz)) return 'US';
    var q = /[?&]cc=(1|971)(&|$)/.exec(location.search);
    if (q) return q[1] === '971' ? 'AE' : 'CA';
    return box.getAttribute('data-cc') || 'IN';
  }

var f = document.getElementById('gate'), nm = document.getElementById('g-name'), cc = document.getElementById('g-cc'), ph = document.getElementById('g-phone'), btn = document.getElementById('g-go'), top = document.getElementById('g-msg'), old = {};
C.forEach(function (c) { var o = document.createElement('option'); o.value = c[0]; o.textContent = c[1] + ' ' + (c[3] ? '+' + c[3] + ' ' : '') + c[2]; cc.appendChild(o); });
cc.value = detect(f);
function hint() { ph.placeholder = (find(cc.value) || C[0])[4]; }
hint(); cc.addEventListener('change', function () { hint(); bad(ph, false); });
function bad(el, on) { el.setAttribute('aria-invalid', on ? 'true' : 'false'); document.getElementById(el.id + '-e').hidden = !on; }
[nm, ph].forEach(function (el) { el.addEventListener('input', function () { bad(el, false); }); });

try { old = JSON.parse(localStorage.getItem('pe_mock_user') || '{}') || {}; } catch (e) {}
if (old.name) {
  var b = document.getElementById('g-back'); b.hidden = false;
  b.querySelector('b').textContent = old.name; b.querySelector('a').href = TEST;
} else if (/[?&]need=1/.test(location.search)) { top.textContent = 'Enter your name and WhatsApp number to open the test.'; top.hidden = false; }
window.addEventListener('pageshow', function () { btn.disabled = false; btn.textContent = 'Start the test'; });

f.addEventListener('submit', function (e) {
  e.preventDefault();
  var name = nm.value.trim().replace(/\s+/g, ' ').slice(0, 60), phone = norm(ph.value, cc.value);
  bad(nm, name.length < 2); bad(ph, !phone);
  if (name.length < 2) { nm.focus(); return; }
  if (!phone) { ph.focus(); return; }
  btn.disabled = true; btn.textContent = 'Opening your test\u2026';
  var kept = false; try { localStorage.setItem('pe_mock_user', JSON.stringify({ name: name, phone: phone })); kept = !!localStorage.getItem('pe_mock_user'); } catch (x) {}
  if (old.phone !== phone) {
    /* someone else on the same phone or laptop starts with a clean test */
    if (old.phone) { try { Object.keys(localStorage).forEach(function (k) { if (/^pe_(mock|pte|celpip)_/.test(k) && k !== 'pe_mock_user') localStorage.removeItem(k); }); } catch (x) {} }
    var url = SHEET + '?name=' + encodeURIComponent(name) + '&phone=' + encodeURIComponent(phone) + '&band=' + encodeURIComponent('Started free ' + NAMES[X] + ' mock test') + '&source=' + X + '-mock-test-start&t=' + Date.now();
    try { fetch(url, { method: 'GET', mode: 'no-cors', keepalive: true }).catch(function () {}); } catch (x) { new Image().src = url; }
    if (typeof window.gtag === 'function') window.gtag('event', 'mock_test_signup', { test_id: X + '-' + num, transport_type: 'beacon' });
  }
  setTimeout(function () { location.href = TEST + (kept ? '' : '?go=1'); }, 350);
});
})();
