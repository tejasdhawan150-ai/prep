#!/usr/bin/env python3
"""Version 3: today's boxes, rebuilt from the student-buyer review (HELD). Usage: python3 -I section.py <site>"""
import glob, os, re, sys
from urllib.parse import quote, unquote
R = sys.argv[1]; SEC = re.compile(r'<section class="co" aria-labelledby="courses">.*?</section>', re.S)
CSS = '''<style id="courses-css">
/* course boxes, version 3 */
.art-body .co .k-in{margin:-4px 0 26px;max-width:46em;font-size:1.08rem;line-height:1.6}
.k3{display:grid;gap:16px}
.k3 article{position:relative;display:flex;flex-direction:column;border:1px solid var(--line-2);border-radius:18px;background:#fff;padding:24px 20px 20px}
.k3 .k-main{border:2px solid var(--blue);padding:27px 19px 19px}
.k-tag{position:absolute;top:-14px;left:18px;padding:4px 12px;border-radius:99px;background:#E8F6EE;color:#0B5F31;font:700 .94rem/1.3 var(--f-body);box-shadow:0 0 0 3px #fff}
.art-body .k3 .k-q{margin:0 0 6px;font:600 1rem/1.4 var(--f-body);color:var(--blue)}
.art-body .k3 h3{margin:0;font:800 1.45rem/1.2 var(--f-head);color:var(--ink);letter-spacing:-.015em}
.art-body .k3 .k-s{margin:5px 0 0;font-size:1rem;line-height:1.5;color:var(--ink-2)}
.k-n{margin:18px 0 0;padding:16px 0;border:solid var(--line);border-width:1px 0}
.k-n b{display:block;font:800 2.1rem/1.1 var(--f-head);color:var(--blue);letter-spacing:-.025em}.k-n span{display:block;margin-top:5px;font-size:1rem;line-height:1.4;color:var(--ink-2)}
.art-body .k3 ul{list-style:none;margin:18px 0 20px;padding:0;display:grid;gap:11px;align-content:start}
.art-body .k3 li{position:relative;margin:0;padding:0 0 0 27px;line-height:1.5;color:var(--ink-2)}.art-body .k3 li b{color:var(--ink);font-weight:600}
.art-body .k3 li::before{content:"";position:absolute;left:4px;top:.34em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg);background:none;border-radius:0}
.art-body .k3 li.no{color:var(--muted)}.art-body .k3 li.no::before{left:2px;top:.72em;width:11px;height:0;border:0;border-top:2px solid var(--muted);transform:none}
.art-body .k3 .k-f{margin:auto 0 12px;font-size:1rem;line-height:1.45;color:var(--ink)}.art-body .k3 .k-f b{font-weight:700}
.art-body .co .k3 .btn{display:flex;width:100%;min-width:0;min-height:54px;margin:0;padding:0 14px;font-size:1.04rem;border-radius:12px;box-shadow:none}
.art-body .k3 .c-sp{background:#fff;color:var(--blue)!important;border:1.5px solid var(--blue);text-decoration:none!important}.art-body .k3 .c-sp:hover{background:var(--blue-lt)}
.art-body .k3 .k-l{display:flex;align-items:center;justify-content:center;min-height:48px;margin:4px 0 -8px;font-weight:600;text-align:center;color:var(--blue);text-decoration:underline;text-underline-offset:3px}
.k-p{display:grid;gap:18px;margin:26px 0 0;padding:22px 20px;border-radius:18px;background:var(--blue-lt)}
.k-p dl{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:16px 20px!important;margin:0!important}.art-body .k-p dl div{margin:0;padding:0;border:0}
.art-body .k-p dt{margin:0;font:800 1.3rem/1.2 var(--f-head);color:var(--ink)}.art-body .k-p dd{margin:3px 0 0;font-size:.97rem;line-height:1.4;color:var(--ink-2)}
.art-body .k-p p{margin:0;font-size:.97rem;line-height:1.5;color:var(--ink-2)}
.art-body .k3 .k-b{margin:0 0 16px;padding:12px 15px;border-radius:12px;background:#E8F6EE;color:#0B5F31;font-size:.98rem;line-height:1.5}
.k-j{display:grid;margin:-8px 0 34px;border-bottom:1px solid var(--line)}.art-body .k-j a{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:50px;border:0;border-top:1px solid var(--line);color:var(--ink-2);text-decoration:none}.k-j b{color:var(--blue);font-weight:700;white-space:nowrap}.k3 article{scroll-margin-top:calc(var(--nav-h,72px) + 26px)}
.k-h{display:grid;gap:14px;margin:24px 0 0}.art-body .k-h p{margin:0;font-size:1.04rem;line-height:1.55}.art-body .co .k-h .btn{display:flex;width:100%;min-width:0;min-height:52px;margin:0;border-radius:12px;box-shadow:none;background:#fff;color:var(--blue)!important;border:1.5px solid var(--blue);text-decoration:none!important}
.k-w{margin:44px 0 0}.art-body .k-w h3{margin:0;font:800 1.32rem/1.25 var(--f-head);color:var(--ink)}.art-body .k-w>p{margin:4px 0 20px;color:var(--ink-2)}.art-body .k-w ol{list-style:none;margin:0;padding:0;counter-reset:k;display:grid;gap:20px}.art-body .k-w li{counter-increment:k;position:relative;margin:0;padding:0 0 0 54px;line-height:1.55;color:var(--ink-2)}.art-body .k-w li::before{content:counter(k);position:absolute;left:0;top:0;width:38px;height:38px;border-radius:50%;background:var(--blue-lt);color:var(--blue);font:800 1.05rem/38px var(--f-head);text-align:center}.k-w li:first-child::before{background:#128C4A!important;color:#fff!important}.art-body .k-w li b{display:block;font:700 1.05rem/1.4 var(--f-head);color:var(--ink)}
@media(min-width:641px){.k-j{display:none}}
@media(min-width:760px){.k-p dl{grid-template-columns:repeat(4,minmax(0,1fr))!important}.k-p{padding:26px 30px}}
@media(min-width:1000px){.art-body .co .k-in{margin-bottom:38px}.k3{grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.k3 article{padding:30px 24px 22px}.k3 .k-main{padding:29px 23px 21px}.k-h{grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:32px}.art-body .co .k-h .btn{width:auto;padding:0 26px}.k-w{margin-top:60px}.art-body .k-w ol{grid-template-columns:repeat(4,minmax(0,1fr));gap:28px}.art-body .k-w li{padding:52px 0 0}
@supports (grid-template-rows:subgrid){.k3{grid-template-rows:repeat(7,auto);row-gap:0}.k3 article{display:grid;grid-row:1/-1;grid-template-rows:subgrid;align-content:start}.art-body .k3 .k-f{align-self:end}}}
</style>
'''
n = 0
for f in sorted(glob.glob(os.path.join(R, '*ielts-coaching-*/index.html'))):
    s = open(f, encoding='utf-8').read(); slug = os.path.basename(os.path.dirname(f)); m = SEC.search(s)
    if not m or 'courses-css' in s: continue
    old = m.group(); svg = re.search(r'<svg.*?</svg>', old, re.S).group(); ask = re.search(rf'text=([^"]+)"[^>]*data-cta="{slug}-course-wa"', old).group(1)
    p = re.search(r"I'm in ([^.]+)\.", unquote(ask)); inn = f"I'm in {p.group(1)} and " if p else ''; india = '₹' in re.search(r'<main.*?</main>', s, re.S).group()
    link = lambda t: 'https://wa.me/919877714284?text=' + quote('Hi PrepEve! ' + t, safe='')
    wa = lambda c, t, k, l: f'<a class="btn {c}" href="{link(t)}" target="_blank" rel="noopener" data-cta="{slug}-{k}">{svg}{l}</a>'
    I = lambda t: (inn + t) if inn else t[0].upper() + t[1:]
    fee = '<p class="k-f"><b>Fee:</b> we tell you on WhatsApp, usually in 5 to 15 minutes. Your message is ready.</p>'
    free = lambda k: f'<a class="k-l" href="#enquiry" data-cta="{slug}-courses-free-{k}">or book a free class first</a>'
    def box(cls, tag, q, name, sub, num, unit, li, best, foot, btn, last):
        return f'<article{cls}>\n<div>{tag}<p class="k-q">{q}</p><h3>{name}</h3><p class="k-s">{sub}</p></div>\n<div class="k-n"><b>{num}</b><span>{unit}</span></div>\n<ul>{li}</ul>\n<p class="k-b"><b>Best for you if</b> {best}</p>\n{foot}\n{btn}\n{last}\n</article>'
    L = lambda *x: ''.join(f'<li>{i}</li>' for i in x)
    live = box(' class="k-main" id="course-live"', '<span class="k-tag">Most popular</span>', 'Is your Writing or Speaking stuck?', 'Live Coaching', 'One-to-one with a trainer for 30 days, so every class is about your mistakes.', 'About 22 hours', '15 live classes of 1.5 hours, just you and your trainer',
        L('<b>Unlimited essays marked by a trainer.</b> You see what is wrong, why it costs marks and how to write it better.', '<b>One-to-one speaking mocks</b>', '<b>5 full mock tests</b>', '<b>Any class time:</b> morning, evening, late night or weekend', '<b>Every class recorded</b> for you to watch again', '<b>Self-Paced course included</b>'), 'you have 30 days and want a trainer to fix what holds your band down.', fee, wa('c-wa', I('I want to know about Live Coaching for IELTS. Please share the fee and class times.'), 'join-live', 'Get the fee on WhatsApp'), free('live'))
    boost = box(' id="course-booster"', '', 'Is your exam coming up soon?', 'Exam Booster', 'A one-to-one IELTS crash course, just before your exam.', '10 hours', 'of revision classes, just you and your trainer',
        L('<b>Your weak areas first,</b> then the rest', '<b>All 4 skills revised:</b> Listening, Reading, Writing and Speaking', '<b>2 full mock tests,</b> marked by a trainer', '<b>A speaking mock</b> with feedback', '<b>Any class time</b> you pick'), 'you have already prepared and your exam is close. If you have 30 days, choose Live Coaching.', fee, wa('c-wa', I('my IELTS exam is soon. I want to know about Exam Booster. Please share the fee and class times. My exam date: '), 'join-booster', 'Get the fee on WhatsApp'), free('booster'))
    sp = box(' id="course-selfpaced"', '', 'Do you study well on your own?', 'Self-Paced', 'A recorded course to watch any time, day or night.', *(('₹4,999', 'one-time payment, for 30 days') if india else ('30 lectures', 'recorded, with 30 days of access')),
        L('<b>30 video lectures</b> on all 4 skills' if india else '<b>All 4 skills:</b> Listening, Reading, Writing and Speaking', '<b>2 full mock tests</b>', '<b>Study notes</b> for every skill' if False else '<b>Study notes</b> to revise from', '<b>WhatsApp</b> for your questions') + '<li class="no">No essay marking or speaking mocks. You can move to a live course later.</li>', 'you are disciplined and mainly need structure and the exam pattern.',
        '<p class="k-f"><b>One payment.</b> Study at your own pace for 30 days.</p>' if india else '<p class="k-f"><b>Price:</b> we tell you on WhatsApp, usually in 5 to 15 minutes. Your message is ready.</p>',
        wa('c-sp', I('I want to join the Self-Paced IELTS course at Rs. 4,999.' if india else 'I want to join the Self-Paced IELTS course. Please share the price.'), 'join-selfpaced', 'Start Self-Paced' if india else 'Get the price on WhatsApp'), free('selfpaced'))
    steps = '''<div class="k-w"><h3>From your free class to exam day</h3><p>This is how 30 days of Live Coaching go.</p>
<ol><li><b>Your free class</b>Nothing to pay. See where you lose marks and keep the study plan, even if you never join.</li><li><b>15 one-to-one classes</b>Your free class decides which skill comes first. No generic lessons.</li><li><b>Unlimited essays marked</b>Plus one-to-one speaking mocks. See what is wrong, why it costs marks and what to change.</li><li><b>5 full mocks, then your exam</b>You practise under real exam conditions, so the day feels familiar.</li></ol></div>
''' if slug == 'online-ielts-coaching-india' else ''
    new = f'''<section class="co" aria-labelledby="courses">
<h2 id="courses">Which IELTS course fits you?</h2>
<p class="k-in"><b>Your first class is free and one-to-one.</b> A trainer checks your level, shows where you lose marks and gives you a study plan to keep, even if you never join. No payment is asked for in that class.</p>
<nav class="k-j" aria-label="Go to a course"><a href="#course-live"><span>I'm stuck at 6 or 6.5</span><b>Live Coaching</b></a><a href="#course-booster"><span>My exam is close</span><b>Exam Booster</b></a><a href="#course-selfpaced"><span>I study well on my own</span><b>Self-Paced</b></a></nav>
<div class="k3">
{live}
{boost}
{sp}
</div>
<div class="k-p"><dl><div><dt>6.5 → 8.5</dt><dd>Taranjeet, in 30 days</dd></div><div><dt>6.0 → 8.0</dt><dd>Pratishtha, now at UCL</dd></div><div><dt>6.5 → 7.5</dt><dd>Deepanshu</dd></div><div><dt>4.7★</dt><dd>on Google, 300+ reviews</dd></div></dl><p>Every student starts from a different place, so we never promise a band.</p></div>
{steps}<div class="k-h"><p><b>Not sure?</b> Send us your last score and exam date. Take your free class, and your trainer recommends the course that fits.</p><a class="btn c-sp" href="{link(I('I need help choosing. Which IELTS course fits me? My last score and exam date: '))}" target="_blank" rel="noopener" data-cta="{slug}-course-wa">{svg}Ask which one fits me</a></div>
</section>'''
    if not india: assert '₹' not in new
    s = s.replace(old, new); assert s.count('</head>') == 1; s = s.replace('</head>', CSS + '</head>'); open(f, 'w', encoding='utf-8').write(s); n += 1
print(n, 'pages, version 3')
