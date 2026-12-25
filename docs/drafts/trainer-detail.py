#!/usr/bin/env python3
"""Full trainer profiles in the open (HELD): 7 clean French pages and the clean IELTS coaching page.
Only facts already published on the homepage, about page and French pages. Run last. Usage: python3 -I trainer-detail.py <site>"""
import os, re, sys
R = sys.argv[1]
FR = ['tef-canada-coaching', 'tcf-canada-coaching', 'french-online-coaching', 'online-french-classes', 'french-tutor-tef-tcf-canada', 'tef-canada', 'tcf-canada']
W = '<span class="nb">%s</span>'
P = {
 'Samuel': ('Native French speaker, fluent in English', [('Experience', '6 years of teaching French'), ('Teaches', 'A1 to C1, from complete beginner to advanced'), ('Exams', 'DELF, TEF Canada and TCF Canada'), ('Speaks', 'French (native) and English')],
   'You learn French the way it is really spoken. Lessons are carefully planned and interactive: you speak from the very first class, while your listening, reading and writing grow alongside. If you get stuck, Samuel switches easily into English, so beginners never feel lost.',
   ['Natural pronunciation', 'Real conversation', 'Speaking confidence'], 'you are starting from zero, or you want to sound natural when you speak.'),
 'Ritika': ('TEF and TCF Canada specialist', [('Experience', '7 years of teaching French'), ('French level', 'C1'), ('Specialises in', 'TEF Canada and TCF Canada'), ('Covers', 'Listening, reading, writing and speaking')],
   'You learn the language and the exam strategy together, task by task, in all four skills. You walk into the exam knowing what the examiner wants, and feeling confident in your French.',
   ['Structured TEF and TCF preparation', 'Exam technique for every task', 'A clear road to NCLC 7'], 'your goal is NCLC 7 for Canada PR.'),
 'Sanjita': ('Founder and trainer, Regulated Canadian Immigration Consultant', [('Licence', 'RCIC R710792'), ('Teaches', 'IELTS, PTE, CELPIP, TOEFL and Duolingo'), ('Focus', 'The band your visa or PR needs')],
   'Sanjita plans your prep around the band your visa or PR needs, so your practice fits your goal.',
   ['A plan for your target band', 'The score your PR route needs'], 'you are taking IELTS for Canada PR or a visa.'),
 'Jennifer': ('IELTS trainer', [('Experience', '14 years'), ('Teaches', 'IELTS, PTE, CELPIP, TOEFL and Duolingo'), ('Focus', 'Clear explanations and test-day confidence')],
   'Jennifer marks your essays, runs your speaking mocks and explains every doubt clearly, so you know exactly what to fix before the exam.',
   ['Essay marking', W % '1-on-1' + ' speaking mocks', 'Doubt support on WhatsApp'], 'you want every mistake explained until it is clear.'),
 'Ashna': ('Reading and Speaking specialist', [('Experience', '10 years'), ('Teaches', 'IELTS, PTE and CELPIP'), ('Focus', 'Reading and Speaking')],
   'Ashna teaches exam strategies, gives you personalised feedback, and builds your fluency and confidence.',
   ['Reading strategies', 'Speaking practice', 'Personalised feedback'], 'Reading or Speaking is holding your band back.')}
CSS = '''<style id="tr-full">
/* full trainer profiles */
@media(max-width:759px){.td-u{display:none}}
.art-body .td-in{margin:-6px 0 24px;max-width:44em;font-size:1.05rem;line-height:1.6}
.td{display:grid;gap:18px}
.td-c{display:flex;flex-direction:column;border:1px solid var(--line-2);border-radius:18px;background:#fff;padding:24px 20px 20px}
.td-h{display:flex;align-items:center;gap:18px;margin:0 0 18px}
.td-h picture{flex:0 0 96px;width:96px;height:96px;border-radius:50%;overflow:hidden;background:#EEF2F8;box-shadow:0 0 0 2px #fff,0 0 0 3.5px var(--line-2)}
.art-body .td-h picture img{display:block;width:100%;height:100%;max-width:none;margin:0;object-fit:cover;object-position:50% 20%;border:0;border-radius:50%;box-shadow:none}
.art-body .td-h h3{margin:0;font:800 1.4rem/1.2 var(--f-head);color:var(--ink);letter-spacing:-.015em}
.art-body .td-h p{margin:4px 0 0;font-size:1rem;line-height:1.4;color:var(--muted)}
.art-body .td-c dl{display:block;margin:0 0 18px;border-bottom:1px solid var(--line)}
.art-body .td-c dl div{display:grid;grid-template-columns:118px minmax(0,1fr);gap:14px;padding:10px 0;border:0;border-top:1px solid var(--line);background:none}
.art-body .td-c dt{margin:0;font:400 1rem/1.45 var(--f-body);color:var(--muted)}.art-body .td-c dd{margin:0;font:600 1rem/1.45 var(--f-body);color:var(--ink)}
.art-body .td-c h4{margin:0 0 4px;font:700 1.04rem/1.4 var(--f-head);color:var(--ink)}
.art-body .td-t{margin:0 0 16px;font-size:1rem;line-height:1.55;color:var(--ink-2)}
.art-body .td-c ul{list-style:none;margin:0 0 18px;padding:0}.art-body .td-c li{position:relative;margin:0 0 7px;padding:0 0 0 27px;line-height:1.5}.art-body .td-c li::before{content:"";position:absolute;left:4px;top:.34em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg);background:none;border-radius:0}
.art-body .td-b{margin:auto 0 18px;padding:12px 16px;border-radius:12px;background:#E8F6EE;color:#0B5F31;font-size:1rem;line-height:1.5}
.art-body .td-c .btn{display:flex;width:100%;min-width:0;min-height:52px;margin:0;padding:0 14px;font-size:1.02rem;border-radius:12px;box-shadow:none;background:#fff;color:var(--blue)!important;border:1.5px solid var(--blue);text-decoration:none!important}.art-body .td-c .btn:hover{background:var(--blue-lt)}
.td .nb{white-space:nowrap}
@media(min-width:760px){.td-2{grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}.td-c{padding:28px 26px 24px}}
@media(min-width:1000px){.td-3{grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.td-3 .td-c{padding:26px 22px 22px}.td-3 .td-h{gap:14px}.td-3 .td-h picture{flex-basis:84px;width:84px;height:84px}.art-body .td-3 .td-c dl div{grid-template-columns:86px minmax(0,1fr);gap:12px}.td-2 .td-h picture{flex-basis:120px;width:120px;height:120px}.art-body .td-2 .td-h h3{font-size:1.6rem}
@supports (grid-template-rows:subgrid){.td{grid-template-rows:repeat(6,auto);row-gap:0}.td .td-c{display:grid;grid-row:1/-1;grid-template-rows:subgrid}.art-body .td .td-b{align-self:end;margin-top:0}}}
</style>
'''
def card(n, pic):
    role, rows, how, ticks, best = P[n]; dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows)
    return (f'<article class="td-c"><div class="td-h">{pic}<div><h3>{n}</h3><p>{role}</p></div></div>\n<dl>{dl}</dl>\n<div><h4>How {n} teaches</h4><p class="td-t">{how}</p></div>\n'
            f'<div class="td-u"><h4>{"You work on" if n in ("Samuel", "Ritika") else "You get"}</h4><ul>' + ''.join(f'<li>{x}</li>' for x in ticks) + f'</ul></div>\n<p class="td-b"><b>Best for you if</b> {best}</p>\n<a class="btn" href="#enquiry">Book a free class with {n}</a></article>\n')
done = 0
for p in FR + ['online-ielts-coaching-india']:
    f = os.path.join(R, p, 'index.html'); s = open(f, encoding='utf-8').read()
    if 'id="tr-full"' in s: continue
    sec = re.search(r'<section class="trs".*?</section>', s, re.S).group(); pics = {}
    for pic, n in re.findall(r'(<picture class="trs-av">.*?</picture>)<div><b>(.*?)</b>', sec, re.S):
        x = pic.replace(' class="trs-av"', ''); lo = n.lower()
        if os.path.exists(os.path.join(R, f'assets/img/{lo}-480.webp')): x = re.sub(r'srcset="[^"]*"', f'srcset="/assets/img/{lo}-240.webp 1x, /assets/img/{lo}-480.webp 2x"', x)
        pics[n] = re.sub(r'width="\d+" height="\d+"', 'width="120" height="120"', x)
    fr = p in FR; assert list(pics) == (['Samuel', 'Ritika'] if fr else ['Sanjita', 'Jennifer', 'Ashna']), (p, list(pics))
    intro = 'Every class is one-to-one with one of these two trainers, and your free demo class is with one of them.' if fr else 'Every live class is one-to-one with one of these trainers. You can message them on WhatsApp between classes.'
    old = re.search(r'<div class="trs-list">.*?</div></div>\s*</div>', sec, re.S).group()
    new = f'<p class="td-in">{intro}</p>\n<div class="td td-{len(pics)}">\n' + ''.join(card(n, x) for n, x in pics.items()) + '</div>'
    s = s.replace(sec, sec.replace(old, new)); assert s.count('class="td-c"') == len(pics), p
    if fr:  # the folded profiles are now open above, so they are not said twice
        s, k = re.subn(r'<details class="fd"><summary><h2 id="profiles">.*?</details>\s*', '', s, flags=re.S); assert k == 1, (p, k)
    s = s.replace('</head>', CSS + '</head>', 1); open(f, 'w', encoding='utf-8').write(s); done += 1
print(done, 'pages with full trainer profiles')
