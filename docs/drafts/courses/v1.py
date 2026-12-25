#!/usr/bin/env python3
"""Concept A, "Which one is you?": redesign of the IELTS courses section.

Usage: python3 -I section.py <site folder>

Finds every page that holds <section class="co" aria-labelledby="courses">,
replaces that section and adds (or refreshes) one <style id="courses-css">
before </head>. Safe to run twice. Checks every page first and writes nothing
at all if any page is not what it expects.
"""
import os
import re
import sys
from html import unescape
from urllib.parse import quote, unquote

OPEN = '<section class="co" aria-labelledby="courses">'
PHONE = '919877714284'
RUPEE = '\u20b9'

WA = ('<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.8 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1-.4-.1-1-.3-1.7-.6-3-1.3-5-4.3-5.1-4.5-.2-.2-1.2-1.6-1.2-3.1s.8-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.1.1.3 0 .5l-.3.5-.5.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.1 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.6.3.1.2.1.8-.1 1.5Z"/></svg>')
SHARE = '<span class="w-lg">We share it on WhatsApp. </span>'
PLAY = '<svg viewBox="0 0 10 12" width="10" height="12" fill="currentColor"><path d="M0 0l10 6-10 6z"/></svg>'

CSS = r'''
/* courses, "Which one is you?" (everything is scoped to #which) */
#which,#which *{box-sizing:border-box}
#which p,#which ul,#which ol,#which dl,#which h3{margin:0;padding:0}
#which p,#which li{font-size:1rem;line-height:1.5;color:var(--ink-2);max-width:none}
#which .w-in{margin:-6px 0 0;font-size:1.05rem;line-height:1.55}
#which .w-boxes{display:grid;gap:16px;margin:18px 0 0}
#which article{display:grid;grid-template-columns:minmax(0,1fr);row-gap:14px;padding:0 20px 4px;border:1px solid var(--line-2);border-radius:18px;background:#fff;scroll-margin-top:calc(var(--nav-h) + 16px)}
/* phone: all three situations on one screen */
#which .w-pick{display:grid;margin:12px 0 0;border-bottom:1px solid var(--line)}
#which .w-pick a{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:48px;border-top:1px solid var(--line);color:var(--ink);text-decoration:none;font-size:1rem;line-height:1.3}
#which .w-pick b{font:700 1rem/1.3 var(--f-head);color:var(--blue);white-space:nowrap}
/* the student speaks */
#which .w-say{position:relative;margin:0 -20px 4px;padding:14px 20px;border-radius:17px 17px 0 0;background:var(--blue-lt);font:700 1.2rem/1.35 var(--f-head);letter-spacing:-.01em;color:var(--ink)}
#which .w-say span{display:block}
#which .w-say::after{content:"";position:absolute;left:28px;bottom:-8px;width:17px;height:17px;background:var(--blue-lt);transform:rotate(45deg);border-radius:0 0 4px 0}
/* the course that answers */
#which .w-top h3{font:800 1.25rem/1.3 var(--f-head);letter-spacing:0;color:var(--ink)}
#which .w-n{margin:3px 0 0;font:800 2.2rem/1.1 var(--f-head);letter-spacing:-.03em;color:var(--blue)}
#which .w-n+p{margin:4px 0 0;line-height:1.4;color:var(--muted)}
#which h4{margin:0 0 4px;padding:0;font:700 1rem/1.4 var(--f-head);letter-spacing:0;color:var(--ink)}
#which .w-chg{padding:14px 0 0;border-top:1px solid var(--line)}
#which .w-chg b{font-weight:600;color:var(--ink)}
/* green ticks */
#which .w-inc ul{list-style:none;display:grid;gap:5px}
#which .w-inc li{position:relative;margin:0;padding:0 0 0 27px;line-height:1.45}
#which .w-inc li::before{content:"";position:absolute;left:4px;top:.3em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg);background:none}
#which .w-inc li b{font-weight:600;color:#0B5F31}
/* one week, drawn */
#which .w-bar{display:flex;gap:5px;margin:6px 0 9px}
#which .w-bar i{flex:1 1 0;display:flex;align-items:center;justify-content:center;height:36px;border-radius:8px;background:var(--blue-lt);color:var(--blue);font:700 .95rem/1 var(--f-head);font-style:normal;white-space:nowrap}
#which .w-bar i.on{background:var(--blue);color:#fff}
#which .w-bar.two i{flex:1 1 auto}
/* phone: the week and the honest answer open with one tap */
#which .w-tg{margin:0;padding:0;border:0;background:none}
#which .w-tg summary{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:48px;padding:0;list-style:none;cursor:pointer;border:solid var(--line);border-width:1px 0;font:600 1rem/1.35 var(--f-body);color:var(--blue)}
#which .w-tg summary::-webkit-details-marker{display:none}
#which .w-tg summary::before{display:none}
#which .w-tg summary::after{content:"+";content:"+" / "";position:static;transform:none;flex:none;font:400 1.6rem/1 var(--f-body);color:var(--blue)}
#which .w-tg[open] summary::after{content:"\2212";content:"\2212" / ""}
#which .w-go .btn{display:flex;width:100%;min-width:0;min-height:54px;margin:0;padding:0 6px;gap:9px;border-radius:12px;box-shadow:none;font-size:1.17rem;text-decoration:none}
#which .btn svg{flex:none}
#which .w-free{display:flex;align-items:center;justify-content:center;min-height:44px;font-size:1rem;text-align:center;color:var(--blue);text-decoration:underline;text-underline-offset:3px}
/* the free class */
#which .w-help{margin:16px 0 0;padding:20px 20px 18px;border-radius:18px;background:var(--blue-lt)}
#which .w-help h3{font:800 1.3rem/1.25 var(--f-head);letter-spacing:-.01em;color:var(--ink)}
#which .w-help h3+p{margin:7px 0 0}
#which .w-help ol{list-style:none;display:grid;gap:9px;margin:14px 0 16px;counter-reset:w}
#which .w-help li{position:relative;margin:0;padding:0 0 0 42px;counter-increment:w}
#which .w-help li::before{content:counter(w);position:absolute;left:0;top:1px;width:29px;height:29px;display:grid;place-items:center;border-radius:50%;background:#fff;color:var(--blue);font:800 1rem/1 var(--f-head)}
#which .w-help li b{display:block;font:700 1rem/1.45 var(--f-head);color:var(--ink)}
#which .w-act{display:grid;gap:10px}
#which .w-act .btn{display:flex;width:100%;min-width:0;min-height:54px;margin:0;padding:0 20px;gap:9px;border-radius:12px;box-shadow:none;font-size:1.17rem;text-decoration:none}
#which .w-act .btn-primary{color:#fff}
#which .w-proof{margin:12px -10px 0;text-align:center}
#which .w-proof span{white-space:nowrap}
#which .w-proof b{font-weight:700;color:var(--ink)}

@media(max-width:640px){
#which .w-chg h4,#which .w-fee h4,#which .w-lg{display:none}
#which .w-fee p{text-align:center;text-wrap:balance}
#which .w-wk,#which .w-ok{display:none}
#which .w-tg[open]~.w-wk,#which .w-tg[open]~.w-ok{display:block}
}
@media(min-width:641px){
#which .w-inc ul{gap:7px}
#which .w-free{min-height:48px}
#which .w-boxes{gap:18px}
#which .w-pick,#which .w-tg{display:none}
#which .w-in{max-width:46em}
#which .w-help ol{grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin:24px 0}
#which .w-help li{padding:40px 0 0}
#which .w-act{grid-template-columns:auto auto;justify-content:center;gap:14px}
#which .w-act .btn{width:auto;min-width:250px}
}
/* tablet: one box per row, two columns inside */
@media(min-width:641px) and (max-width:999px){
#which article{grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:28px;row-gap:22px;padding:0 24px 20px;grid-template-areas:"say say" "top inc" "chg inc" "wk ok" "fee go"}
#which .w-say{grid-area:say;margin:0 -24px 4px;padding:18px 24px}
#which .w-say::after{left:32px}
#which .w-say span{display:inline}
#which .w-top{grid-area:top}#which .w-chg{grid-area:chg}#which .w-inc{grid-area:inc}
#which .w-wk{grid-area:wk}#which .w-ok{grid-area:ok}#which .w-fee{grid-area:fee}#which .w-go{grid-area:go}
#which .w-help{padding:28px}
}
/* computer: three equal boxes, every row lines up */
@media(min-width:1000px){
#which .w-in{font-size:1.1rem}
#which .w-boxes{grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:32px}
#which article{display:flex;flex-direction:column;gap:22px;padding:0 24px 12px}
#which .w-go{margin-top:auto}
#which .w-go .btn{font-size:18.75px}
#which .w-say{margin:0 -24px 6px;padding:20px 24px 19px;font-size:1.25rem}
#which .w-say::after{left:32px}
#which .w-n{font-size:2.5rem}
#which .w-top h3{font-size:1.35rem}
#which .w-inc li{white-space:nowrap}
#which .w-wk,#which .w-fee{padding:20px 0 0;border-top:1px solid var(--line)}
#which .w-chg{padding-top:20px}
#which .w-help{margin-top:26px;padding:32px 36px 28px}
#which .w-help h3{font-size:1.5rem}
#which .w-help ol{gap:36px}
}
/* small computers: a little less padding so nothing is squeezed */
@media(min-width:1000px) and (max-width:1159px){
#which .w-boxes{gap:16px}
#which article{padding-left:18px;padding-right:18px}
#which .w-say{margin-left:-18px;margin-right:-18px;padding-left:18px;padding-right:18px}
#which .w-say::after{left:26px}
}
@supports(grid-template-rows:subgrid){@media(min-width:1000px){
#which article{display:grid;grid-row:span 8;grid-template-rows:subgrid;row-gap:22px}
#which .w-go{margin-top:0}
}}
'''


def stop(msg):
    sys.exit('STOPPED, nothing was written: ' + msg)


def link(text):
    return 'https://wa.me/%s?text=%s' % (PHONE, quote(text, safe=''))


def box(slug, key, say, name, big, cap, chg, inc, more, wk, ok, fee, button, msg, free):
    ticks = ''.join('<li>%s</li>' % x for x in inc)
    return f'''<article id="course-{key}" aria-labelledby="course-{key}-h">
<p class="w-say"><span>{say[0]}</span> <span>{say[1]}</span></p>
<div class="w-top"><h3 id="course-{key}-h">{name}</h3><p class="w-n">{big}</p><p>{cap}</p></div>
<div class="w-chg"><h4>What changes for you</h4><p><b>{chg[0]}</b> {chg[1]}</p></div>
<div class="w-inc"><h4>What is included</h4><ul>{ticks}</ul></div>
<details class="w-tg"><summary>{more}</summary></details>
<div class="w-wk"><h4>{wk[0]}</h4>{wk[1]}<p>{wk[2]}</p></div>
<div class="w-ok"><h4>{ok[0]}</h4><p>{ok[1]}</p></div>
<div class="w-fee"><h4>{fee[0]}</h4><p>{fee[1]}</p></div>
<div class="w-go"><a class="btn c-wa" href="{link(msg)}" target="_blank" rel="noopener" data-cta="{slug}-join-{key}">{WA}{button}</a><a class="w-free" href="#enquiry" data-cta="{slug}-courses-free-{key}">{free}</a></div>
</article>'''


def build(slug, place, india):
    """place is 'Delhi', 'the UAE' ... or None on the all-India page."""
    r = RUPEE
    at = "I'm in %s and " % place if place else ''
    at_stop = "I'm in %s. " % place if place else ''
    week = ('<div class="w-bar" aria-hidden="true"><i class="on">M</i><i>T</i><i class="on">W</i><i>T</i>'
            '<i class="on">F</i><i>S</i><i class="on">S</i></div>')
    first = '<div class="w-bar two" aria-hidden="true"><i class="on">Weak areas first</i><i>Then the rest</i></div>'
    own = '<div class="w-bar" aria-hidden="true">' + ('<i>%s</i>' % PLAY) * 7 + '</div>'

    live = box(
        slug, 'live',
        ("I\u2019m stuck at 6 or 6.5.", "I need 7 or more."),
        'Live Coaching', '22 hours', 'of live 1-on-1 classes in 30 days',
        ("You stop guessing why your score won\u2019t move.",
         'A trainer tells you exactly what to change, and you practise until the mistake is gone.'),
        ['Unlimited essays marked', 'One-to-one speaking mocks', '5 full-length mock tests',
         'WhatsApp doubt support',
         f'<b>Self-Paced ({r}4,999) included</b>' if india else '<b>Self-Paced course included</b>'],
        'Your week, and how far 7 really is',
        ('What your week looks like', week,
         'A 1.5-hour class every other day, at the time you pick: morning, evening, late night or weekend. '
         'Each one is recorded for you to watch again.'),
        ('How far is 7?',
         'From 6.5 exactly, you need one more band in total, such as half a band more in two skills. '
         'You rarely need to fix everything.'),
        ('The fee',
         SHARE + 'Asking is free, and so is your first class. We usually reply in 5&nbsp;to&nbsp;15&nbsp;minutes.'),
        'Get the fee on WhatsApp',
        f'Hi PrepEve! {at}I want to join Live Coaching for IELTS. Please share the fee and class times.',
        'or book a free class first')

    boost = box(
        slug, 'booster',
        ('My exam is close.', "I don\u2019t feel ready yet."),
        'Exam Booster', '10 hours', 'of 1-on-1 revision classes',
        ('You stop trying to revise everything at once.',
         'A trainer gives you a short list of what to fix first.'),
        ['All 4 modules revised', '2 full mock tests', 'Both mocks marked by a trainer',
         'A speaking mock with feedback', 'Class times you pick'],
        'Your 10 hours. Are they enough?',
        ('How the 10 hours go', first,
         'Your trainer finds where you lose marks now and starts there. '
         'The 2 full mocks give you practice under real exam conditions before the day.'),
        ('Are 10 hours enough?',
         'They are for revision, not for starting from zero. If you have a month and are stuck below your band, '
         'Live Coaching gives you 22 hours.'),
        ('The fee',
         SHARE + 'Tell us your exam date. We usually reply in 5&nbsp;to&nbsp;15&nbsp;minutes.'),
        'Get the fee on WhatsApp',
        f'Hi PrepEve! {at_stop}My IELTS exam is soon and I want to join the Exam Booster course. '
        'Please share the fee and class times.',
        'or book a free class first')

    selfp = box(
        slug, 'selfpaced',
        ('I study well on my own.', 'I just need a clear plan.'),
        'Self-Paced',
        f'{r}4,999' if india else '30 lectures',
        'paid once, for 30 days of access' if india else 'on video, to watch any time',
        ('You stop hunting for what to study next.',
         'You get structure and the exam pattern. You bring the discipline.'),
        ['30 recorded video lectures', 'All 4 modules covered', '2 full mock tests', 'Study notes',
         'WhatsApp for questions'] if india else
        ['30 days of access', 'All 4 modules covered', '2 full mock tests', 'Study notes', 'WhatsApp for questions'],
        'Your week, and what you don\u2019t get',
        ('What your week looks like', own,
         'No class times to keep. Watch one lecture a day and you finish all 30 in your 30 days. '
         'Stuck? Ask us on WhatsApp.'),
        ('What you don\u2019t get',
         'No marked essays and no speaking mocks. If you find you need them, you can move to a live course later.'),
        ('The fee',
         f'One payment of {r}4,999. A&nbsp;single IELTS test costs {r}20,900 from 1 January 2027.' if india else
         SHARE + 'Asking is free. We usually reply in 5&nbsp;to&nbsp;15&nbsp;minutes.'),
        'Start Self-Paced' if india else 'Get the fee on WhatsApp',
        f'Hi PrepEve! {at}I want to join the Self-Paced IELTS course at Rs. 4,999.' if india else
        f'Hi PrepEve! {at}I want to join the Self-Paced IELTS course. Please share the fee.',
        'or check your level in a free class')

    ask = (f"Hi PrepEve! {at_stop}Which IELTS course fits me? Please share the details and fees.")
    why = (f'A free class will tell you. Every IELTS test costs {r}20,900 from 1 January 2027, so find out what to fix '
           'before you book again.' if india else
           'A free class will tell you. Find out what to fix before you book your next test.')
    return f'''{OPEN}
<h2 id="courses">Which one is you?</h2>
<div id="which">
<p class="w-in">Three IELTS courses, Academic or General Training. Find the line that sounds like you.</p>
<nav class="w-pick" aria-label="Go to a course">
<a href="#course-live"><span>I’m stuck at 6 or 6.5</span><b>Live Coaching</b></a>
<a href="#course-booster"><span>My exam is close</span><b>Exam Booster</b></a>
<a href="#course-selfpaced"><span>I study well on my own</span><b>Self-Paced</b></a>
</nav>
<div class="w-boxes">
{live}
{boost}
{selfp}
</div>
<div class="w-help">
<h3>Not sure which one is you?</h3>
<p>{why}</p>
<ol>
<li><b>A trainer checks your level</b>One-to-one, no payment asked.</li>
<li><b>You see where you lose marks</b>And which course fits you.</li>
<li><b>You keep the study plan</b>It is yours even if you never join.</li>
</ol>
<div class="w-act"><a class="btn btn-primary" href="#enquiry" data-cta="{slug}-courses-free-class">Book a free class</a><a class="btn c-wa" href="{link(ask)}" target="_blank" rel="noopener" data-cta="{slug}-course-wa">{WA}Ask us on WhatsApp</a></div>
<p class="w-proof"><span><b>15,000+</b> students trained.</span> <span><b>4.7 stars</b> on Google from 300+ reviews.</span></p>
</div>
</div>
</section>'''


def convert(path, s):
    def need(ok, msg):
        if not ok:
            stop('%s: %s' % (path, msg))

    need(s.count(OPEN) == 1, 'expected one courses section, found %d' % s.count(OPEN))
    need(s.count('</head>') == 1, 'expected one </head>')
    need('id="enquiry"' in s, 'no form with id="enquiry" for the free class buttons')
    need('<main' in s and '</main>' in s, 'no <main>')
    i = s.index(OPEN)
    j = s.find('</section>', i)
    need(j > 0, 'the courses section is not closed')
    j += len('</section>')
    old = s[i:j]
    need(old.count('<section') == 1, 'there is a section inside the courses section')

    m = re.search(r'data-cta="([a-z0-9-]+)-join-live"', old)
    need(m, 'no {slug}-join-live link')
    slug = m.group(1)
    for tail in ('join-live', 'join-booster', 'join-selfpaced', 'course-wa'):
        need('data-cta="%s-%s"' % (slug, tail) in old, 'link %s-%s is missing' % (slug, tail))
    a = re.search(r'<a\b[^>]*data-cta="%s-join-live"[^>]*>' % re.escape(slug), old)
    h = a and re.search(r'href="https://wa\.me/%s\?text=([^"]+)"' % PHONE, a.group(0))
    need(h, 'the Live Coaching WhatsApp link does not have the expected number')
    text = unescape(unquote(h.group(1)))
    m = re.fullmatch(r"Hi PrepEve! (?:I['\u2019]m in (.+?) and )?I want to join Live Coaching for IELTS\..*", text, re.S)
    need(m, 'cannot read the place from this message: %r' % text)
    place = m.group(1)

    main = s[s.index('<main'):s.index('</main>')]
    india = RUPEE in unescape(main)
    new = build(slug, place, india)
    need(india or RUPEE not in new, 'rupee sign on a page outside India')
    out = s[:i] + new + s[j:]

    out = re.sub(r'<style id="courses-css">.*?</style>\n?', '', out, flags=re.S)
    out = out.replace('</head>', '<style id="courses-css">%s</style>\n</head>' % CSS, 1)

    for x in ('course-live', 'course-booster', 'course-selfpaced', 'which', 'courses', 'courses-css'):
        need(out.count('id="%s"' % x) == 1, 'id "%s" is used more than once' % x)
    return out, slug, place, india


def main():
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        sys.exit('usage: python3 -I section.py <site folder>')
    todo = []
    for d, dirs, files in os.walk(sys.argv[1]):
        dirs[:] = sorted(x for x in dirs if x not in ('.git', 'node_modules'))
        for f in sorted(files):
            if not f.endswith('.html'):
                continue
            p = os.path.join(d, f)
            with open(p, encoding='utf-8', newline='') as fh:
                s = fh.read()
            if OPEN in s:
                todo.append((p, s) + convert(p, s))
    if not todo:
        stop('no page has %s' % OPEN)
    for p, s, out, slug, place, india in todo:
        if out != s:
            with open(p, 'w', encoding='utf-8', newline='') as fh:
                fh.write(out)
        print('%-9s %-8s %-34s %s' % ('written' if out != s else 'same', 'India' if india else 'no rupee', slug, place or '(no place)'))
    print('%d pages' % len(todo))


if __name__ == '__main__':
    main()
