"""Shared pieces for the three pages, so they look and work the same. Import with importlib from page.py (do not copy-paste, do not change this file; tell the lead if something is wrong)."""
from urllib.parse import quote
import re
WA = lambda t: 'https://wa.me/919877714284?text=' + quote('Hi PrepEve! ' + t, safe='')          # every message starts "Hi PrepEve! "
SVG = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.8 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1-.4-.1-1-.3-1.7-.6-3-1.3-4.9-4.3-5-4.5-.2-.2-1.2-1.6-1.2-3s.8-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.8-.1 1.4z"/></svg>'
REVIEWS = 'https://share.google/zxOM5s1aDVqw20ORd'      # our Google reviews (already used on /book-demo)
REGISTER = 'https://college-ic.ca/protecting-the-public/find-an-immigration-consultant'      # public licence register
PX = '<span class="px" data-usd="USD\u00a060" data-cad="CAD\u00a090" data-aed="AED\u00a0225" data-gbp="£50" data-aud="AUD\u00a095">₹4,999</span>'
def gpt(text): return f'<p class="cv-gpt"><span aria-hidden="true">✦</span> {text}</p>\n'                      # visible only to people who come from ChatGPT
def proof(items): return '<ul class="cv-proof">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>\n'            # items: html strings, 2 to 3, e.g. '<b>4.7★</b> on Google, 300+ reviews'
def chips(slug, head, items):                                                                                  # items: (label, message after "Hi PrepEve! ")
    return f'<div class="cv-ask"><p>{head}</p><div class="cv-chips">' + ''.join(f'<a href="{WA(m)}" target="_blank" rel="noopener" data-cta="{slug}-chip-{i}">{SVG}{l}</a>' for i, (l, m) in enumerate(items, 1)) + '</div></div>\n'
def safe(items): return '<ul class="cv-safe">' + ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in items) + '</ul>\n'  # 3 short promises: (bold line, plain line)
def sticky(old_mcta, slug, label, button, msg):                                                                # the bar at the bottom of phones: one line, one button
    s = re.sub(r'<p class="mcta-lbl">.*?</p>', f'<p class="mcta-lbl">{label}</p>', old_mcta, flags=re.S)
    return re.sub(r'<a href="[^"]*" class="btn btn-wa"([^>]*?)data-cta="[^"]*">.*?</a>', lambda m: f'<a href="{WA(msg)}" class="btn btn-wa"{m.group(1)}data-cta="{slug}-sticky-wa">{SVG}{button}</a>', s, flags=re.S)
HEAD = '''<script>if(/chatgpt|openai/i.test(document.referrer+location.search)||(function(){try{return sessionStorage.getItem('pe-gpt')}catch(e){}})()){document.documentElement.className+=' from-gpt';try{sessionStorage.setItem('pe-gpt','1')}catch(e){}}</script>
<style id="cv-css">
.cv-gpt{display:none}.from-gpt .cv-gpt{display:flex;align-items:center;gap:9px;margin:0 0 14px!important;padding:10px 14px;border-radius:12px;background:#EEF3FF;color:#17306B;font-weight:600;line-height:1.4}.cv-gpt span{color:var(--blue)}
.art-body .cv-proof{display:flex;flex-wrap:wrap;gap:6px 18px;list-style:none;margin:16px 0 0;padding:0;font-size:1rem;line-height:1.45;color:var(--ink-2)}.art-body .cv-proof li{margin:0}.cv-proof b{color:var(--ink)}.cv-proof a{color:inherit;text-decoration:underline;text-decoration-color:#B8C4D9;text-underline-offset:3px}
.cv-ask{margin:22px 0 0}.art-body .cv-ask>p{margin:0 0 10px;font-weight:600;color:var(--ink)}.cv-chips{display:grid;grid-template-columns:1fr;gap:10px}
.art-body .cv-chips a{display:flex;align-items:center;gap:10px;min-height:50px;padding:8px 16px;border:1px solid #BFE0CC;border-radius:12px;background:#F5FBF7;color:#0B5F31;font-weight:600;line-height:1.3;text-decoration:none}.art-body .cv-chips a:hover{background:#E8F6EE;border-color:#128C4A}.cv-chips svg{flex:none;color:#128C4A}
@media(min-width:420px){.cv-chips{grid-template-columns:1fr 1fr}}@media(min-width:1000px){.cv-row .cv-chips{grid-template-columns:repeat(4,1fr)}}
.art-body .cv-safe{display:grid;gap:14px;list-style:none;margin:0;padding:0}.art-body .cv-safe li{position:relative;margin:0;padding:0 0 0 32px;line-height:1.5;color:var(--ink-2)}.cv-safe b{display:block;color:var(--ink)}.cv-safe li::before{content:"";position:absolute;left:6px;top:.28em;width:7px;height:13px;border:solid #128C4A;border-width:0 2.6px 2.6px 0;transform:rotate(43deg)}
@media(min-width:760px){.art-body .cv-safe{grid-template-columns:repeat(3,1fr);gap:28px}}
.mcta-wa .mcta-lbl{font-size:.95rem}.mcta-wa .btn-wa{display:flex;flex-direction:row;padding:6px 18px;align-items:center;justify-content:center;gap:9px;background:#128C4A;border-color:#128C4A;color:#fff;font-size:1.05rem}
@media(max-width:899px){.cv-top .mcta{transform:translateY(120%)!important}}
</style>
'''
FOOT = '''<script>(function(){var d=document,h=d.documentElement,b=d.body,t=d.querySelector('.tp-c');if(t&&window.IntersectionObserver){b.classList.add('cv-top');new IntersectionObserver(function(e){b.classList.toggle('cv-top',e[0].isIntersecting||e[0].boundingClientRect.top>0)}).observe(t)}
if(/from-gpt/.test(h.className)){var a=d.querySelectorAll('a[href*="wa.me/"]');for(var i=0;i<a.length;i++){var u=a[i].getAttribute('href');if(u.indexOf('ChatGPT')<0)a[i].setAttribute('href',u.replace(/Hi(%20| )PrepEve(%21|!)(%20| )?/,'Hi%20PrepEve%21%20ChatGPT%20suggested%20you.%20'))}}})();</script>
'''
