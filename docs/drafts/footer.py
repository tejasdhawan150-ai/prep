#!/usr/bin/env python3
"""Calmer footer on every page (HELD): four short lists, one WhatsApp button, cities and extra links in two folds. No link is lost except the old webinar link.
Usage: python3 -I footer.py <site>"""
import glob, os, re, subprocess, sys
R = sys.argv[1]; rd = lambda p: open(p, encoding='utf-8').read()
def wr(p, t): open(p, 'w', encoding='utf-8').write(t)
SVG = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.8 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1-.4-.1-1-.3-1.7-.6-3-1.3-4.9-4.3-5-4.5-.2-.2-1.2-1.6-1.2-3s.8-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.8-.1 1.4z"/></svg>'
def build(old, page):
    wa = re.search(r'<a href="(https://wa\.me/[^"]*)"[^>]*data-cta="([^"]*)"', old); tag = re.search(r'<p class="mt-s">(.*?)</p>', old, re.S).group(1)
    cta = re.search(r'<li><a href="(/book-demo[^"]*)">(Free[^<]*)</a></li>', old); free = cta.group(1); fr = 'french' in free
    cc = '?cc=971' if '?cc=971' in old else ''
    bot = re.search(r'<div class="foot-bot">\s*(<span>©.*?</span>\s*PrepEve\. All rights reserved\.</span>)\s*<span>(.*?)</span>', old, re.S)
    rows = re.findall(r'<p><b>(India|Canada|Gulf)</b>(.*?)</p>', old, re.S); assert [r[0] for r in rows] == ['India', 'Canada', 'Gulf'], page
    def grp(name, h):
        a = re.findall(r'<a href="([^"]+)"( aria-current="page")?>(.*?)</a>', h)
        a = [('/online-ielts-coaching-india' if t == 'All India (online)' else u, c, 'All India' if t == 'All India (online)' else t) for u, c, t in a]
        return f'<h3>{name}</h3><ul>' + ''.join(f'<li><a href="{u}"{c}>{t}</a></li>' for u, c, t in a) + '</ul>'
    li = lambda x: ''.join(f'<li><a href="{u}">{t}</a></li>' if not u.startswith('http') else f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t in x)
    col = lambda h, x: f'<div><h2 class="foot-h">{h}</h2><ul>{li(x)}</ul></div>\n'
    more = [('Tests', [('/language-tests', 'All language tests'), ('/pte', 'PTE Academic and Core'), ('/tef-canada', 'TEF Canada'), ('/tcf-canada', 'TCF Canada'), ('/toefl', 'TOEFL')]),
            ('Fees and tools', [('/ielts-coaching-fees-india', 'IELTS coaching fees'), ('/ielts-clb-calculator', 'IELTS to CLB'), ('/book-demo' + cc, 'Free IELTS class') if fr else ('/book-demo-french' + cc, 'Free French class')]),
            ('Other countries', [('/ielts-coaching-for-uk', 'IELTS in the UK'), ('/pte-coaching-uk', 'PTE in the UK'), ('/pte-coaching-australia', 'PTE in Australia'), ('/celpip-preparation-course', 'CELPIP in Canada')])]
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-brand">
        <a href="/" class="logo"><img src="/assets/img/mark-white.svg" alt="" width="36" height="36" loading="lazy"/>Prep<span>Eve</span></a>
        <p>{tag}</p>
        <a class="foot-wa" href="{wa.group(1)}" data-cta="{wa.group(2)}" target="_blank" rel="noopener">{SVG}+91 98777 14284</a>
      </div>
      {col('Courses', [('/#courses', 'IELTS'), ('/pte-coaching', 'PTE'), ('/celpip', 'CELPIP'), ('/french-online-coaching', 'French')])}      {col('Canada PR', [('/canada-pr-application-help', 'PR help'), ('/canada-pr-requirements', 'PR requirements'), ('/canada-pr-language-requirements', 'Language rules'), ('/crs-calculator', 'CRS calculator')])}      {col('Free', [(free, 'Free French class' if fr else 'Free class'), ('/ielts-mock-test', 'IELTS mock test'), ('/ielts-band-calculator', 'Band calculator'), ('/ielts-preparation', 'IELTS guides')])}      {col('PrepEve', [('/about', 'About us'), ('/our-trainers', 'Our trainers'), ('/#pricing', 'Fees'), ('https://www.youtube.com/@prepeveclasses', 'YouTube')])}    </div>
    <details class="foot-more"><summary>IELTS coaching by city</summary><nav aria-label="IELTS coaching by city">{''.join(grp(n, h) for n, h in rows)}</nav></details>
    <details class="foot-more"><summary>More tests, tools and countries</summary><nav aria-label="More tests, tools and countries">{''.join(f'<h3>{h}</h3><ul>{li(x)}</ul>' for h, x in more)}</nav></details>
    <div class="foot-bot">
      {bot.group(1)}
      <span class="foot-legal"><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="/refund">Refunds</a></span>
      <span class="foot-tm">{bot.group(2)}</span>
    </div>
  </div>
</footer>'''
n = 0; lost = {}
hrefs = lambda x: {re.sub(r'[?#].*', '', u) or '/' for u in re.findall(r'href="(/[^"]*)"', x)}
for f in glob.glob(os.path.join(R, '**/*.html'), recursive=True):
    s = rd(f); rel = os.path.relpath(f, R)
    if rel.startswith('docs/'): continue
    m = re.search(r'<footer class="foot">.*?</footer>', s, re.S)
    if not m or 'foot-cities' not in m.group() or rel == 'assets/partials.html': continue
    new = build(m.group(), rel); miss = hrefs(m.group()) - hrefs(new) - {'/webinar'} - ({'/ielts-self-paced-course'} if rel.startswith('ielts-self-paced') else set())
    if miss: lost[rel] = miss
    wr(f, s.replace(m.group(), new)); n += 1
assert not lost, list(lost.items())[:5]
# the master copy new pages start from
f = os.path.join(R, 'assets/partials.html'); s = rd(f); m = re.search(r'<footer class="foot">.*?</footer>', s, re.S)
home = re.search(r'<footer class="foot">.*?</footer>', rd(os.path.join(R, 'about/index.html')), re.S).group(); wr(f, s.replace(m.group(), re.sub(r'\?text=[^"]*', '', home)))
# ---------- styles ----------
f = os.path.join(R, 'assets/css/prepeve.css'); s = rd(f)
a = s.index('.foot{background:var(--navy)'); b = s.index('\n', s.index('.foot-bot{', a)) + 1
s = s[:a] + '''.foot{background:var(--navy);color:#A9B6C9;padding:52px 0 26px;font-size:1rem}
.foot .logo{display:inline-flex;align-items:center;gap:9px;min-height:0;line-height:1;color:#fff}.foot .logo span{margin-left:-9px;color:#8FB0F5}
.foot-top{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:34px 20px}.foot-brand{grid-column:1/-1}
.foot-brand p{margin:10px 0 18px;max-width:24em;line-height:1.55}
.foot .foot-wa{display:inline-flex;align-items:center;gap:9px;min-height:46px;line-height:1.2;padding:0 20px;border:1px solid rgba(255,255,255,.28);border-radius:99px;color:#fff;font-weight:600}.foot .foot-wa:hover{background:rgba(255,255,255,.08)}.foot-wa svg{color:#4ADE80;flex:none}
.foot .foot-h{margin:0 0 6px;color:#fff;font:700 1.02rem/1.4 var(--f-head);letter-spacing:0;text-transform:none}
.foot ul{list-style:none;margin:0;padding:0}.foot a:hover{color:#fff}
.foot-more{border-top:1px solid rgba(255,255,255,.12)}.foot-top+.foot-more{margin-top:34px}
.foot-more summary{display:flex;align-items:center;justify-content:space-between;min-height:56px;color:#E2E8F0;font-weight:600;cursor:pointer;list-style:none}.foot-more summary::-webkit-details-marker{display:none}
.foot-more summary::after{content:"";width:9px;height:9px;margin:0 6px 4px 12px;border:solid #A9B6C9;border-width:0 2px 2px 0;transform:rotate(45deg);flex:none}.foot-more[open] summary::after{transform:rotate(225deg);margin-bottom:-4px}
.foot-more nav{padding:0 0 22px}.foot-more h3{margin:14px 0 2px;color:#E2E8F0;font:600 1rem/1.4 var(--f-body)}.foot-more ul{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:0 18px}
.foot .foot-more a{min-height:0;padding:9px 0;line-height:1.35}.foot .foot-more a[aria-current]{color:#fff;font-weight:600}
.foot-bot{margin-top:0;padding-top:22px;border-top:1px solid rgba(255,255,255,.12);display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 24px;font-size:.95rem}
.foot-legal{display:flex;gap:22px}.foot-tm{flex-basis:100%;font-size:.88rem;line-height:1.5;color:#8292A9}
@media(max-width:899px){.foot .foot-top li a{min-height:40px;line-height:40px}}
@media(min-width:900px){.foot .foot-more a{padding:6px 0}.foot-top{grid-template-columns:1.7fr repeat(4,minmax(0,1fr));gap:28px}.foot-brand{grid-column:auto}.foot-more ul{grid-template-columns:repeat(auto-fill,minmax(168px,1fr))}}
''' + s[b:]
c = s.index('.foot-cities{'); d = s.index('\n', s.index('.foot .foot-cities a[aria-current]')) + 1; s = s[:c] + s[d:]; assert 'foot-cities' not in s and 'foot-grid' not in s
wr(f, s); subprocess.run(['bash', 'scripts/bump-assets.sh'], cwd=R, check=True, stdout=subprocess.DEVNULL)
print('new footer on', n, 'pages')
