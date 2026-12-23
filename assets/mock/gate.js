/* Private testing: pages that load this file stay closed until the access code is given (link ?k=CODE, or typed once). */
(function () {
'use strict';
var HASH = '88d668b2b9b8b31b57991aed66bfeb8c441589435d3348ec3dd654f1c882f1df';
window.PE_PRIVATE = true;
window.PE_KEY = '';
function hash(t) {
  return crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)).then(function (b) {
    return [].map.call(new Uint8Array(b), function (x) { return ('0' + x.toString(16)).slice(-2); }).join('');
  });
}
var key = '', m = location.search.match(/[?&]k=([^&]+)/);
try { key = localStorage.getItem('pe_room') || ''; } catch (e) {}
if (m) { key = decodeURIComponent(m[1]); history.replaceState(null, '', location.pathname + location.hash); }
document.documentElement.style.visibility = 'hidden';
function show() { document.documentElement.style.visibility = ''; }
window.PE_GATE = new Promise(function (open) {
  function test(k, bad) {
    hash(k).then(function (h) {
      if (h !== HASH) return bad();
      window.PE_KEY = k; try { localStorage.setItem('pe_room', k); } catch (e) {}
      show(); open();
    }, bad);
  }
  function ask() {
    function draw() {
      document.body.innerHTML = '<main style="max-width:420px;margin:12vh auto;padding:24px;font:16px/1.5 system-ui,sans-serif;color:#0F172A"><h1 style="font-size:1.4rem;margin:0 0 8px">This page is private</h1><p style="margin:0 0 16px">Enter your access code to continue.</p><form><label for="rk" style="display:block;font-weight:600;margin:0 0 6px">Access code</label><input id="rk" autocomplete="off" autocapitalize="off" spellcheck="false" style="width:100%;box-sizing:border-box;min-height:48px;padding:10px 12px;border:1px solid #64748B;border-radius:10px;font:inherit"><p id="re" role="alert" style="color:#B91C1C;min-height:1.5em;margin:6px 0"></p><button style="min-height:48px;width:100%;border:0;border-radius:999px;background:#1A56DB;color:#fff;font:700 1rem system-ui,sans-serif">Continue</button></form></main>';
      show();
      document.querySelector('form').onsubmit = function (e) {
        e.preventDefault();
        hash(document.getElementById('rk').value.trim()).then(function (h) {
          if (h !== HASH) { document.getElementById('re').textContent = 'That code is not right. Please check it and try again.'; return; }
          try { localStorage.setItem('pe_room', document.getElementById('rk').value.trim()); } catch (x) {}
          location.reload();
        });
      };
    }
    if (document.body) draw(); else document.addEventListener('DOMContentLoaded', draw);
  }
  if (key) test(key, ask); else ask();
});
})();
