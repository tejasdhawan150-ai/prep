"""IELTS city pages: add the 'courses' section and say class, not batch.
Usage: city-courses.py <site folder>. Safe to run twice."""
import re, sys, glob, os
root = sys.argv[1].rstrip('/')
SKIP = ('fees-india', 'for-', 'online')
CSS = '''<style>.crs{display:grid;gap:12px;margin:14px 0 12px}@media(min-width:760px){.crs{grid-template-columns:repeat(3,minmax(0,1fr))}}.crs-c{border:1px solid var(--line);border-radius:14px;background:#fff;padding:16px 16px 14px}.crs-top{border:2px solid var(--blue)}.crs-tag{display:inline-block;background:var(--blue);color:#fff;font-size:.74rem;font-weight:700;padding:3px 9px;border-radius:999px;margin-bottom:6px}.crs h3{margin:0 0 6px!important;font-size:1.12rem}.crs ul{margin:0 0 10px!important;padding-left:18px}.crs li{margin:0 0 5px;font-size:.95rem;line-height:1.45}.crs-fee{margin:0!important;font-weight:700;color:var(--ink);font-size:.95rem}</style>'''
def block(city, fee):
    return CSS + f'''
<h2 id="courses">Which IELTS courses can you join from {city}?</h2>
<p>Choose one of three courses, for IELTS Academic or General Training. You learn online from home, and your first class is free.</p>
<div class="crs">
<div class="crs-c crs-top"><span class="crs-tag">Most popular</span><h3>Live Coaching</h3><ul><li>About <b>22 hours</b> of live one-to-one teaching: 15 classes of 1.5 hours in 30 days</li><li>Class times you choose: morning, evening or night</li><li>Unlimited essays marked by a trainer</li><li>1-on-1 speaking mocks and 5 full mock tests</li></ul><p class="crs-fee">Fee shared on WhatsApp</p></div>
<div class="crs-c"><h3>1-on-1 Mentorship</h3><ul><li>Everything in Live Coaching</li><li>Your own dedicated coach</li><li>A study plan built for you</li><li>Priority feedback within 4 hours</li></ul><p class="crs-fee">Fee shared on WhatsApp</p></div>
<div class="crs-c"><h3>Self-Paced</h3><ul><li>30 recorded lectures covering all 4 modules</li><li>2 full mock tests and study notes</li><li>Your questions answered on WhatsApp</li><li>30 days of access</li></ul><p class="crs-fee">{fee}</p></div>
</div>
<p>Preparing for another test? We also teach <a href="/pte-coaching">PTE</a>, <a href="/celpip">CELPIP</a> and <a href="/french-online-coaching">French for Canada PR</a>.</p>

'''
# sentences about other institutes keep the word batch
KEEP = re.compile(r'Doha|crossing the city for a batch|across Chennai traffic')
n = 0; words = 0
for f in sorted(glob.glob(root + '/ielts-coaching-*/index.html')):
    d = os.path.basename(os.path.dirname(f)).replace('ielts-coaching-', '')
    if d.startswith(SKIP): continue
    s = o = open(f, encoding='utf-8').read()
    m = re.search(r'Self-Paced costs ₹4,999 in (.+?) too', s); a = re.search(r'From (.+?) or anywhere else, the plans', s)
    city = m.group(1) if m else a.group(1) if a else {'canada': 'Canada'}[d]
    fee = '₹4,999, one-time' if m else 'Fee shared on WhatsApp'
    if 'id="courses"' not in s:
        i = s.find('<nav class="toc"')
        if i > 0:
            k = s.index('<h2 ', s.index('</nav>', i))
            s = s[:k] + block(city, fee) + s[k:]
            s = s[:i] + s[i:].replace('<ol>', '<ol><li><a href="#courses">Courses</a></li>', 1)
        else:
            k = s.index('<h2 id="why-online"') if '<h2 id="why-online"' in s else s.index('<h2 id="fees"')
            s = s[:k] + block(city, fee) + s[k:]
    def cls(m):
        global words
        t = m.group(0)
        if not re.search(r'\bbatch', t, re.I) or KEEP.search(t): return t
        words += len(re.findall(r'\bbatch', t, re.I))
        return re.sub(r'\bBatches\b', 'Classes', re.sub(r'\bbatches\b', 'classes', re.sub(r'\bBatch\b', 'Class', re.sub(r'\bbatch\b', 'class', t))))
    head, body = s[:s.index('<body')], s[s.index('<body'):]
    fix = lambda x: re.sub(r'(?<=[.>"!?])[^.<>"]*\bbatch(?:es)?\b[^.<>"]*', cls, x)
    s = fix(head) + fix(body)
    s = s.replace('%20batch%20timings', '%20class%20timings')
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print(n, 'pages;', words, 'batch words changed')
