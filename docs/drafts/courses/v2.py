#!/usr/bin/env python3
"""Concept B: one main offer (Live Coaching) and two smaller choices.

Usage: python3 -I section.py <site>

Finds every page with <section class="co" aria-labelledby="courses">, swaps in the new
section and adds one <style id="courses-css"> before </head>. Safe to run twice: the second
run writes the same bytes. Every page is checked first; if anything is missing on any page,
nothing at all is written.
"""
import html
import re
import sys
from pathlib import Path
from urllib.parse import quote, unquote

PHONE = "919877714284"
OPEN = '<section class="co" aria-labelledby="courses">'
SEC = re.compile(re.escape(OPEN) + r".*?</section>", re.S)
STYLE = re.compile(r'<style id="courses-css">.*?</style>\n?', re.S)
WA_ICON = (
    '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 '
    "15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.8 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1-.4-.1-1-.3-1.7-.6-3-1.3-5-4.3-5.1-4.5"
    "-.2-.2-1.2-1.6-1.2-3.1s.8-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.1.1.3 0 .5l-.3.5-.5.5c-.1.2-.3.3-.1.6"
    ".2.3.8 1.3 1.7 2.1 1.1 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.6.3.1.2.1.8-.1 1.5Z\"/></svg>"
)

CSS = """<style id="courses-css">
/* courses: one main plan, two smaller choices. Everything is scoped to #cx. */
#cx{--gr:#128C4A;--gr-lt:#E8F6EE;--gr-dk:#0B5F31;color:var(--ink-2);font-size:1rem;line-height:1.55}
#cx p,#cx ul,#cx ol,#cx dl,#cx dd,#cx h3,#cx h4{margin:0;padding:0}
#cx ul,#cx ol{list-style:none}
#cx li{margin:0;padding:0}
#cx h3{font:800 1.5rem/1.2 var(--f-head);letter-spacing:-.02em;color:var(--ink);scroll-margin-top:calc(var(--nav-h) + 24px)}
#cx h4{font:700 1.12rem/1.3 var(--f-head);letter-spacing:-.01em;color:var(--ink)}
#cx span.cx-w,#cx .cx-n span.cx-w{display:none}
#cx .cx-in{margin:-8px 0 12px;max-width:40em;font-size:1.05rem}
#cx .cx-go{margin:0 0 30px}
#cx .cx-fee{margin:10px 0 0;color:var(--muted)}
#cx .cx-fee a{white-space:nowrap}
#cx .cx-go a,#cx .cx-fee a,#cx .cx-end p a{padding:12px 0;color:var(--blue);font-weight:600;text-decoration:underline;text-underline-offset:3px}
/* boxes */
#cx .cx-main,#cx .cx-alt article{position:relative;background:#fff;border:1px solid var(--line-2);border-radius:20px;padding:22px 18px 18px}
#cx .cx-main{border:2px solid var(--blue);padding:28px 17px 17px;display:grid;grid-template-columns:minmax(0,1fr);row-gap:22px}
#cx .cx-tag{position:absolute;top:-16px;left:18px;padding:5px 14px;border-radius:99px;background:var(--gr-lt);color:var(--gr-dk);font:700 .95rem/1.3 var(--f-body);box-shadow:0 0 0 3px #fff}
#cx .cx-big{margin:5px 0 0;font:600 1.12rem/1.4 var(--f-head);letter-spacing:-.01em;color:var(--ink)}
#cx .cx-for{margin:6px 0 0}
#cx .cx-n{margin:16px 0 0;padding:16px 0 0;border-top:1px solid var(--line)}
#cx .cx-n b{display:block;font:800 2.2rem/1.08 var(--f-head);letter-spacing:-.03em;color:var(--blue)}
#cx .cx-n span{display:block;margin:5px 0 0}
#cx .cx-n strong{font-weight:700;color:var(--ink)}
/* the 30 days */
#cx .cx-top,#cx .cx-mid{display:grid;grid-template-columns:minmax(0,1fr);row-gap:22px}
#cx .cx-cal{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:5px;margin:10px 0 12px}
#cx .cx-cal i{display:grid;place-items:center;height:28px;border-radius:8px;background:var(--bg-2);color:var(--muted);font:500 .95rem/1 var(--f-body);font-style:normal}
#cx .cx-cal i:nth-child(odd){background:var(--blue);color:#fff;font-weight:700}
#cx .cx-cal i:last-child{grid-column:span 5;background:var(--gr-lt);color:var(--gr-dk);font-weight:700}
#cx .cx-key{display:grid;gap:4px;line-height:1.45}
#cx .cx-key li{position:relative;padding:0 0 0 28px}
#cx .cx-key li::before{content:"";position:absolute;left:0;top:.22em;width:16px;height:16px;border-radius:5px;background:var(--blue)}
#cx .cx-key li+li::before{background:var(--bg-2);box-shadow:inset 0 0 0 1px var(--line-2)}
#cx .cx-key b{font-weight:700;color:var(--ink)}
/* free class to exam day */
#cx .cx-st{margin:14px 0 0}
#cx .cx-st li{position:relative;padding:0 0 12px 46px;line-height:1.45}
#cx .cx-st li:last-child{padding-bottom:0}
#cx .cx-st li::before{content:"";position:absolute;left:16px;top:0;bottom:0;width:2px;background:var(--line-2)}
#cx .cx-st li:last-child::before{display:none}
#cx .cx-st i{position:absolute;left:0;top:-3px;width:34px;height:34px;display:grid;place-items:center;border-radius:50%;background:var(--blue-lt);color:var(--blue);font:800 1rem/1 var(--f-head);font-style:normal;box-shadow:0 0 0 4px #fff}
#cx .cx-st li:first-child i{background:var(--gr);color:#fff;font-size:1.17rem}
#cx .cx-st b{display:block;margin:0 0 2px;font:700 1.03rem/1.35 var(--f-head);color:var(--ink)}
#cx .cx-st li:first-child b span{color:var(--gr-dk)}
/* ticks */
#cx .cx-tk{display:grid;gap:7px;margin:9px 0 0}
#cx .cx-tk li{position:relative;padding:0 0 0 28px;line-height:1.45}
#cx .cx-tk li::before{content:"";position:absolute;left:5px;top:.26em;width:6px;height:12px;border:solid var(--gr);border-width:0 2.5px 2.5px 0;transform:rotate(43deg)}
#cx .cx-tk .cx-no::before{left:3px;top:.68em;width:11px;height:0;border-width:0 0 2.5px;border-color:var(--faint,#94A3B8);transform:none}
#cx .cx-tk .cx-no{color:var(--muted)}
#cx .cx-tk b{font-weight:700;color:var(--ink)}
/* results */
#cx .cx-rs{display:grid;grid-template-columns:repeat(3,auto);justify-content:space-between;gap:8px;margin:10px 0 0}
#cx .cx-rs div{margin:0}
#cx .cx-rs dt{margin:0;font:800 1.12rem/1.3 var(--f-head);letter-spacing:-.03em;color:var(--ink);white-space:nowrap}
#cx .cx-rs dt span{color:var(--blue)}
#cx .cx-rs dd{margin:2px 0 0;font-size:.97rem;line-height:1.35}
#cx .cx-rs dd b{display:block;font-weight:700;color:var(--ink)}
#cx p.cx-gg{margin:2px 0 0;color:var(--muted)}
#cx p.cx-hon{margin:10px 0 0;line-height:1.45;color:var(--muted)}
/* asking for the fee */
#cx .cx-ask{margin:0 -18px -18px;padding:20px 18px 18px;border-radius:0 0 18px 18px;background:var(--bg-2)}
#cx .cx-ask p{margin:5px 0 0}
#cx .cx-ask .cx-msg{position:relative;margin:12px 0 0;padding:11px 14px;border-radius:14px 14px 4px 14px;background:var(--gr-lt);color:var(--gr-dk);line-height:1.45}
#cx .cx-bt{display:grid;gap:10px;margin:14px 0 0}
/* buttons: at 1.17rem bold, white on this green passes the contrast check for large text */
#cx .btn{display:flex;width:100%;min-width:0;min-height:52px;margin:0;padding:12px 14px;border-radius:12px;font-size:1.17rem;font-weight:800;line-height:1.25;box-shadow:none;text-decoration:none}
#cx .btn svg{flex:none;width:22px;height:22px}
#cx .cx-ln{background:#fff;color:var(--blue);border:1.5px solid var(--blue)}
#cx .cx-ln:hover{background:var(--blue-lt)}
#cx a:focus-visible{outline:3px solid var(--blue);outline-offset:3px;border-radius:8px}
#cx .btn:focus-visible{border-radius:12px}
/* the two smaller choices */
#cx .cx-less{margin:30px 0 12px;font:700 1.2rem/1.35 var(--f-head);letter-spacing:-.01em;color:var(--ink)}
#cx .cx-alt{display:grid;gap:16px}
#cx .cx-alt article{display:grid;grid-template-columns:minmax(0,1fr);row-gap:13px;align-content:start}
#cx .cx-alt h3{font-size:1.35rem}
#cx .cx-alt .cx-big{margin:4px 0 0;font-size:1.05rem}
#cx .cx-alt .cx-n{display:flex;align-items:center;gap:14px;margin:0;padding:12px 0 0}
#cx .cx-alt .cx-n b{flex:none;font-size:1.8rem}
#cx .cx-alt .cx-n span{margin:0;line-height:1.35}
#cx .cx-alt .cx-tk{gap:7px;margin:0}
@media(max-width:759px){#cx .cx-wl{display:none}}
/* extra detail: tap to open on phones, always open on computers */
#cx .cx-mo{margin:0;padding:0;border:0;background:none}
#cx .cx-mo summary{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:48px;margin:-4px 0;padding:0;border-top:1px solid var(--line);cursor:pointer;font-weight:600;color:var(--blue)}
#cx .cx-mo summary::-webkit-details-marker{display:none}
#cx .cx-mo summary::after{content:"+";content:"+" / "";font:400 1.5rem/1 var(--f-head);margin-top:-5px}
#cx .cx-mo[open] summary::after{content:"\\2212";content:"\\2212" / ""}
#cx .cx-mo dl{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;padding:8px 0 4px}
#cx .cx-mo dl div{margin:0}
#cx .cx-mo dt{margin:0 0 2px;font:700 1.03rem/1.35 var(--f-head);color:var(--ink)}
#cx .cx-mo dd{line-height:1.5}
/* still not sure */
#cx .cx-end{margin:22px 0 0;display:grid;gap:12px}
#cx .cx-end b{color:var(--ink)}
@media(max-width:379px){#cx .btn{padding:12px 8px;font-size:1.05rem}#cx .c-wa{background:#0E733C}#cx .cx-cal{gap:4px}}
@media(min-width:641px){
#cx .cx-go{margin-bottom:40px}
#cx .cx-main{padding:38px 32px 32px;row-gap:36px}
#cx .cx-tag{left:30px}
#cx h3{font-size:1.75rem}
#cx .cx-big{font-size:1.3rem}
#cx .cx-ask{padding:26px 28px}
#cx .cx-ask{margin:0;border-radius:16px}
#cx .cx-bt{grid-template-columns:1fr 1fr;gap:14px}
#cx .cx-alt article{padding:28px 24px 24px}
}
@media(min-width:760px){
#cx .cx-mo[open] summary{display:none}
#cx .cx-tk .cx-no{display:none}
#cx .cx-mo dl{gap:16px;padding:20px 0 0;border-top:1px solid var(--line)}
#cx .cx-rs{display:block;margin-top:4px}
#cx .cx-rs div{display:grid;grid-template-columns:6.6rem minmax(0,1fr);align-items:baseline;gap:12px;padding:10px 0;border-bottom:1px solid var(--line)}
#cx .cx-rs dt{font-size:1.25rem;line-height:1.2}
#cx .cx-rs dd{margin:0;font-size:1rem}
#cx .cx-rs dd b{display:inline}
#cx p.cx-hon{margin-top:12px}
#cx .cx-top,#cx .cx-mid{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:36px;align-items:start}
#cx .cx-cal i{height:34px}
#cx .cx-st{display:grid;grid-template-columns:1fr 1fr;gap:22px 36px}
#cx .cx-st li{padding-bottom:0}
#cx .cx-st li::before{display:none}
#cx .cx-tk{gap:12px;margin-top:14px}
#cx .cx-alt{grid-template-columns:1fr 1fr;grid-template-rows:repeat(5,auto);gap:0 20px}
#cx .cx-alt article{grid-row:1/-1;grid-template-rows:subgrid;row-gap:20px;align-content:stretch}
#cx .cx-end{grid-template-columns:minmax(0,1fr) 270px;gap:28px;align-items:center}
}
@media(min-width:1000px){
#cx span.cx-w,#cx .cx-n span.cx-w{display:inline;margin:0}
#cx .cx-p{display:none}
#cx .cx-in{margin:-12px 0 16px;font-size:1.12rem}
#cx .cx-main{padding:48px 44px 44px;row-gap:52px;border-radius:24px}
#cx .cx-tag{left:42px}
#cx .cx-top,#cx .cx-mid{grid-template-columns:minmax(0,1fr) 410px;gap:64px}
#cx h3{font-size:2.1rem}
#cx h4{font-size:1.25rem}
#cx .cx-big{margin-top:10px;font-size:1.45rem;line-height:1.35}
#cx .cx-for{margin-top:8px}
#cx .cx-n{margin-top:26px;padding-top:26px}
#cx .cx-n b{font-size:3rem}
#cx .cx-n span{margin-top:8px}
#cx .cx-cal{gap:6px;margin:14px 0 16px}
#cx .cx-cal i{height:40px}
#cx .cx-st{grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin-top:24px}
#cx .cx-st li{padding:56px 28px 0 0}
#cx .cx-st li:last-child{padding-right:0}
#cx .cx-st li:not(:last-child)::before{display:block;left:0;right:0;top:19px;bottom:auto;width:auto;height:2px}
#cx .cx-st i{top:0;width:40px;height:40px;box-shadow:0 0 0 7px #fff}
#cx .cx-rs div{grid-template-columns:8.6rem minmax(0,1fr);padding:12px 0}
#cx .cx-rs dt{font-size:1.6rem}
#cx .cx-ask{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px 40px;align-items:center;padding:30px 32px 32px}
#cx .cx-ask .cx-msg{margin:0}
#cx .cx-fee{margin-top:16px}
#cx .cx-mo dl{gap:18px;padding-top:24px}
#cx .cx-mo dt{font-size:1.08rem}
#cx .cx-bt{grid-column:1/-1;margin:0;gap:40px}
#cx .cx-less{margin:60px 0 20px;font-size:1.5rem}
#cx .cx-alt{gap:0 24px}
#cx .cx-alt article{padding:32px 32px 30px;row-gap:22px}
#cx .cx-alt h3{font-size:1.6rem}
#cx .cx-alt .cx-big{margin-top:6px;font-size:1.18rem}
#cx .cx-alt .cx-n{padding-top:20px}
#cx .cx-alt .cx-n b{font-size:2.35rem}
#cx .cx-alt .cx-tk{gap:11px}
#cx .cx-end{margin-top:48px}
}
@media(min-width:1000px) and (max-width:1199px){#cx .cx-st b{font-size:.97rem}#cx .cx-st li{padding-right:22px}}
/* the site makes its base text bigger on very wide screens, but this column stays 1040px */
@media(min-width:1800px){#cx,#cx .cx-rs dd{font-size:.94rem}#cx .cx-st b{font-size:.96rem}#cx .cx-st li{padding-right:18px}#cx .cx-rs dt{font-size:1.5rem}}
</style>
"""


def die(msg):
    sys.exit("STOP: " + msg + " (nothing was written)")


def wa(text):
    return f"https://wa.me/{PHONE}?text={quote(text, safe='')}"


def esc(s):
    return html.escape(s, quote=False)


def btn(cls, href, cta, label, course=""):
    name = f' aria-label="{label} for {course}"' if course else ""
    return (f'<a class="btn {cls}" href="{html.escape(href)}" target="_blank" rel="noopener" data-cta="{cta}"{name}>'
            f"{WA_ICON}{label}</a>")


def ticks(items, cls="cx-tk"):
    # an item that starts with "- " is something the course does not include: grey dash, no tick
    # an item that starts with "+ " is left out on phones, where the calendar key already says it
    kind = {"- ": ' class="cx-no"', "+ ": ' class="cx-wl"'}
    row = lambda i: f"<li{kind[i[:2]]}>{i[2:]}</li>" if i[:2] in kind else f"<li>{i}</li>"
    return f'<ul class="{cls}">' + "".join(map(row, items)) + "</ul>"


def more(label, rows):
    return (f'<details class="cx-mo"><summary>{label}</summary><dl>'
            + "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in rows) + "</dl></details>")


def build(slug, place, india):
    me = f"I'm in {place} and " if place else ""
    m_live = f"Hi PrepEve! {me}I want to join Live Coaching for IELTS. Please share the fee and class times."
    m_boost = (f"Hi PrepEve! {me}my IELTS exam is soon." if place else "Hi PrepEve! My IELTS exam is soon.") + \
        " I want to join the Exam Booster course. Please share the details and fee."
    m_self = f"Hi PrepEve! {me}I want to join the Self-Paced IELTS course" + \
        (" at Rs. 4,999." if india else ". Please share the price.")
    m_which = "Hi PrepEve! " + (f"I'm in {place}. " if place else "") + \
        "Which IELTS course fits me? Please share the details and fees."

    intro = ("Every IELTS test costs ₹20,900 from 1 January 2027. Find out what is holding your band down before you book again."
             if india else
             "Taking the test again does not fix the mistake that costs you marks. Find out what it is before you book again.")
    days = "".join(f"<i>{d}</i>" for d in range(1, 31)) + "<i>Next: your exam</i>"
    steps = [
        ("Your free class", "Nothing to pay. See where you lose marks and keep the study plan, even if you never join."),
        ("15 one-to-one classes", "Your free class decides which skill comes first. No generic lessons."),
        ("Unlimited essays marked", "Plus 1-on-1 speaking mocks. See what is wrong, why it costs marks and what to change."),
        ("5 full mocks, then your exam", "Real exam conditions, so the day itself feels familiar."),
    ]
    also = [
        "<b>Any class time,</b><span class=\"cx-p\"> weekends too</span><span class=\"cx-w\"> morning, evening, late night or weekend</span>",
        "<b>Every class recorded</b> to watch again",
        "+ <b>WhatsApp help</b> between classes",
        "<b>Self-Paced course</b> " + ("worth ₹4,999<span class=\"cx-w\">, with 30 video lectures</span>" if india else "with 30 <span class=\"cx-w\">video </span>lectures<span class=\"cx-w\"> and study notes</span>"),
        "<b>Academic or General Training</b><span class=\"cx-w\">, any band from 6&nbsp;to&nbsp;8+</span>",
    ]
    self_n = ("₹4,999", 'one-time<span class="cx-w"> payment</span>, for 30 days') if india else ("30 lectures", "recorded, for 30 days")
    self_t = (["30 recorded video lectures", "All 4 IELTS modules, study notes", "2 full mock tests", "WhatsApp for questions"] if india else
              ["All 4 IELTS modules", "Study notes", "2 full mock tests", "WhatsApp for questions"])

    link = f'<a href="{html.escape(wa(m_live))}" target="_blank" rel="noopener" data-cta="{slug}-courses-live-top">Ask for it now</a>'

    out = f"""{OPEN}
<h2 id="courses">Stuck at 6 or 6.5? Here is your 30-day IELTS plan</h2>
<div id="cx">
<p class="cx-in">{intro}</p>
<p class="cx-go">Need less? See <a href="#exam-booster">Exam Booster</a> or <a href="#self-paced">Self-Paced</a>.</p>
<article class="cx-main">
<span class="cx-tag">Most popular</span>
<div class="cx-top">
<div>
<h3 id="live-coaching">Live Coaching</h3>
<p class="cx-big">Find what costs you marks. Then fix it with your own trainer.</p>
<p class="cx-for">Best if your Writing or Speaking is stuck.</p>
<p class="cx-n"><b>About 22 hours</b><span><strong>just you and your trainer.</strong> The whole class is about your mistakes.<span class="cx-w"> In a group you share the time. Here, all of it is yours.</span></span></p>
<p class="cx-fee">Fee: shared on WhatsApp. {link}</p>
</div>
<div>
<h4>Your 30 days</h4>
<div class="cx-cal" aria-hidden="true">{days}</div>
<ul class="cx-key"><li><b>15 class days,</b> 1.5 hours each<span class="cx-w">, you pick the time</span></li><li><b>Between:</b> ask doubts on WhatsApp<span class="cx-w">, send essays</span></li></ul>
</div>
</div>
<div>
<h4>From your free class to exam day</h4>
<ol class="cx-st">{"".join(f'<li><i aria-hidden="true">{n}</i><b>{t}</b>{d}</li>' for n, (t, d) in enumerate(steps, 1))}</ol>
</div>
<div class="cx-mid">
<div>
<h4>Also included</h4>
{ticks(also)}
</div>
<div>
<h4>Real results from our students</h4>
<p class="cx-gg">Rated 4.7 on Google from 300+ reviews</p>
<dl class="cx-rs">
<div><dt>6.5 <span aria-hidden="true">→</span> 8.5</dt><dd><b>Taranjeet</b> in 30 days<span class="cx-w">, Canada PR</span></dd></div>
<div><dt>6.0 <span aria-hidden="true">→</span> 8.0</dt><dd><b>Pratishtha</b> now at UCL<span class="cx-w">, UK</span></dd></div>
<div><dt>6.5 <span aria-hidden="true">→</span> 7.5</dt><dd><b>Deepanshu</b></dd></div>
</dl>
<p class="cx-hon">Every student starts from a different place, so we never promise a band.</p>
</div>
</div>
<div class="cx-ask">
<div>
<h4>What does it cost?</h4>
<p>We tell you on WhatsApp, usually in 5 to 15 minutes. Your message is ready:</p>
</div>
<p class="cx-msg">{esc(m_live)}</p>
<div class="cx-bt">{btn("c-wa", wa(m_live), slug + "-join-live", "Get the fee on WhatsApp", "Live Coaching")}<a class="btn cx-ln" href="#enquiry" data-cta="{slug}-courses-live-free">Try a free class first</a></div>
</div>
</article>
<p class="cx-less">Need something smaller?</p>
<div class="cx-alt">
<article>
<div><h3 id="exam-booster">Exam Booster</h3><p class="cx-big">Already prepared and your exam is close? Revise your weak areas first.</p></div>
<p class="cx-n"><b>10 hours</b><span>of one-to-one revision<span class="cx-w"> classes</span></span></p>
{ticks(["All 4 IELTS modules revised", "2 full mock tests, trainer-marked", "A speaking mock with feedback", "Any class time you pick"])}
{more("How Exam Booster works", [
    ("Who it is for", "You have already prepared and your exam is close. If you have 30 days, choose Live Coaching."),
    ("How it works", "A trainer revises all 4 modules with you, your weak areas first. You also sit 2 full mocks."),
    ("What happens next", "Start with a free class. A trainer checks your level and shows where you lose marks."),
])}
{btn("c-wa", wa(m_boost), slug + "-join-booster", "Get the fee on WhatsApp", "Exam Booster")}
</article>
<article>
<div><h3 id="self-paced">Self-Paced</h3><p class="cx-big">Study well alone? Get a clear structure and learn the exam pattern.</p></div>
<p class="cx-n"><b>{self_n[0]}</b><span>{self_n[1]}</span></p>
{ticks(self_t + ["- No essay marking or speaking mocks"])}
{more("How Self-Paced works", [
    ("Who it is for", "You are disciplined and study well alone. You mainly need structure and the exam pattern."),
    ("How it works", "Watch the lectures at any time for 30 days, take 2 full mocks and ask your questions on WhatsApp."),
    ("What it leaves out", "No trainer-marked essays and no speaking mocks. You can move to a live course later."),
])}
{btn("c-wa", wa(m_self), slug + "-join-selfpaced", "Start on WhatsApp" if india else "Get the price on WhatsApp", "Self-Paced")}
</article>
</div>
<div class="cx-end">
<p><b>Not sure?</b> In your <a href="#enquiry" data-cta="{slug}-courses-fit-free">free class</a>, a trainer recommends the course that fits you.</p>
{btn("cx-ln", wa(m_which), slug + "-course-wa", "Ask which one fits me")}
</div>
<script>if(matchMedia("(min-width:760px)").matches)document.querySelectorAll("#cx details").forEach(function(d){{d.open=true}})</script>
</div>
</section>"""
    return out


def plan_page(path):
    t = path.read_text(encoding="utf-8")
    found = SEC.findall(t)
    if len(found) != 1 or t.count(OPEN) != 1:
        die(f"{path}: expected one course section, found {t.count(OPEN)}")
    old = found[0]
    for need in ('id="courses"', "join-live", "join-booster", "join-selfpaced", "course-wa"):
        if need not in old:
            die(f"{path}: the old section has no {need}")
    if t.count("</head>") != 1:
        die(f"{path}: expected one </head>")
    if 'id="enquiry"' not in t:
        die(f"{path}: no #enquiry form to link to")
    main = re.search(r"<main\b.*?</main>", t, re.S)
    if not main:
        die(f"{path}: no <main>")
    if re.search(r'id="(cx|live-coaching|exam-booster|self-paced)"', t.replace(old, "")):
        die(f"{path}: an id used by the new section is already on the page")
    slug = re.search(r'data-cta="([a-z0-9-]+)-join-live"', old)
    if not slug:
        die(f"{path}: cannot read the page name from data-cta")
    slug = slug.group(1)
    links = re.findall(r"https://wa\.me/(\d+)\?text=([^\"]*)", old)
    if len(links) < 4 or any(n != PHONE for n, _ in links):
        die(f"{path}: WhatsApp links are not what we expect")
    live = re.search(r'href="https://wa\.me/\d+\?text=([^"]*)"[^>]*data-cta="[^"]*-join-live"', old)
    msg = unquote(html.unescape(live.group(1))) if live else ""
    m = re.fullmatch(r"Hi PrepEve! (?:I'm in (.+?) and )?I want to join Live Coaching for IELTS\. Please share the fee and class times\.", msg)
    if not m:
        die(f"{path}: cannot read the place from the old message: {msg!r}")
    india = "₹" in main.group(0)
    new = build(slug, m.group(1), india)
    if not india and re.search(r"₹|\bRs\b|\bINR\b|\b[Rr]upee", unquote(new)):
        die(f"{path}: rupee sign on a page outside India")
    if "\u2014" in new or "\u2014" in CSS:
        die(f"{path}: em dash in the new section")
    t2 = STYLE.sub("", t.replace(old, new))
    t2 = t2.replace("</head>", CSS + "</head>")
    return t2, slug, m.group(1) or "(no city)", india


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 -I section.py <site>")
    site = Path(sys.argv[1])
    pages = [p for p in sorted(site.rglob("*.html")) if OPEN in p.read_text(encoding="utf-8", errors="replace")]
    if not pages:
        die(f"no page with the course section under {site}")
    ready = [(p, *plan_page(p)) for p in pages]
    for p, text, slug, place, india in ready:
        p.write_text(text, encoding="utf-8")
        print(f"ok  {slug:32} {place:22} {'India' if india else 'no rupee'}")
    print(f"{len(ready)} pages done")


main()
