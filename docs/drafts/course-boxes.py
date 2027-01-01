#!/usr/bin/env python3
"""City pages: show the three courses as light boxes instead of plain text.
Usage: python3 -I course-boxes.py <site folder> [slug...]   (HELD: publish only on the owner's yes)"""
import glob, os, re, sys
R = sys.argv[1]; only = set(sys.argv[2:])
CSS = '''
/* course boxes */
.cb{display:grid;gap:14px;margin:0 0 20px}
.cb article{border:1px solid var(--line-2);border-radius:16px;padding:20px;background:#fff}
.art-body .cb h3{margin:0;font:800 1.22rem/1.25 var(--f-head);color:var(--ink);letter-spacing:-.01em}
.art-body .cb p{margin:3px 0 14px;font-size:.96rem;color:var(--muted)}
.art-body .cb ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.art-body .cb li{margin:0;padding:0 0 0 26px;position:relative;line-height:1.45}
.art-body .cb li::before{content:"";position:absolute;left:3px;top:.36em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg);background:none}
@media(min-width:900px){.cb{grid-template-columns:repeat(3,1fr);gap:22px;margin-bottom:28px}.cb article{padding:26px 24px}}
'''
BOX = '''<div class="cb">
<article><h3>Live Coaching</h3><p>1-on-1 with a trainer, for 30 days</p><ul><li>15 live classes of 1.5 hours</li><li>Class times whenever you want</li><li>Every essay marked</li><li>1-on-1 speaking mocks</li><li>5 full mock tests</li></ul></article>
<article><h3>1-on-1 Mentorship</h3><p>Your own coach, start to finish</p><ul><li>Everything in Live Coaching</li><li>A study plan made for you</li><li>Feedback within 4 hours</li></ul></article>
<article><h3>Self-Paced</h3><p>Learn on your own, for 30 days</p><ul><li>30 recorded lectures</li><li>2 full mock tests</li><li>Study notes</li></ul></article>
</div>'''
n = 0
for f in sorted(glob.glob(os.path.join(R, 'ielts-coaching-*/index.html'))):
    slug = os.path.basename(os.path.dirname(f)); s = open(f, encoding='utf-8').read()
    if (only and slug not in only) or 'class="clean-top"' not in s or 'class="cb"' in s: continue
    dl = re.search(r'(<h2 id="courses">.*?</h2>\n)<dl>.*?</dl>', s, re.S); assert dl, slug
    s = s[:dl.start()] + dl.group(1) + BOX + s[dl.end():]
    i = s.index('/* one review */'); s = s[:i] + CSS.lstrip() + s[i:]
    open(f, 'w', encoding='utf-8').write(s); n += 1
print(n, 'pages with course boxes')
