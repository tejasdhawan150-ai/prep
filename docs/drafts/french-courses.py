#!/usr/bin/env python3
"""French course boxes with full detail (HELD). Replaces the #fees section on five French pages; run after clean-french.py.

Run:  python3 -I section.py <site folder>
Safe to run again: it replaces its own output.
"""
import re
import sys
from pathlib import Path

# ---------- prices (copied from FACTS.md, and plain arithmetic on them) ----------
FULL = {"usd": 1219, "cad": 1699, "aed": 4479, "inr": 89999}
HALF = {"usd": 679, "cad": 945, "aed": 2489, "inr": 49999}
LEVEL = {"usd": 359, "cad": 499, "aed": 1319, "inr": 26499}


def times(p, n):
    return {k: v * n for k, v in p.items()}


def less(a, b):
    return {k: a[k] - b[k] for k in a}


def inr(n):
    """89999 -> 89,999 and 105996 -> 1,05,996"""
    s = str(n)
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    head = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", head)
    return head + "," + tail


def px(p):
    return (
        f'<span class="px" data-usd="USD {p["usd"]:,}" data-cad="CAD {p["cad"]:,}" '
        f'data-aed="AED {p["aed"]:,}">₹{inr(p["inr"])}</span>'
    )


TWO_TOTAL = times(HALF, 2)
LEVEL_TOTAL = times(LEVEL, 4)
SAVE_FULL = less(LEVEL_TOTAL, FULL)
SAVE_TWO = less(LEVEL_TOTAL, TWO_TOTAL)

# ---------- wording that changes per page ----------
BASE = {
    "trainer": "trainer",
    "same_prep": "Same test preparation",
    "full_who": "Best if you are starting from zero and want one clear route to NCLC 7 for Canada PR.",
    "full_next": "Your free class comes first. Your {trainer} checks your level and plans your route to NCLC 7.",
}
PAGES = {
    "tef-canada-coaching": {
        "prep": "TEF Canada preparation",
        "same_prep": "Same TEF Canada preparation",
        "then": "TEF Canada practice on the real task types and timing",
        "test_h": "Then you practise for TEF&nbsp;Canada",
        "test_p": "Once your French is strong enough, you practise all four modules task by task under real timing. "
                  "Your writing is marked, and both speaking tasks are rehearsed live with your trainer.",
        "marked": "Your trainer marks against the criteria examiners use, so you know what is costing you marks.",
    },
    "tcf-canada-coaching": {
        "prep": "TCF Canada preparation",
        "same_prep": "Same TCF Canada preparation",
        "then": "TCF Canada practice on the real task types and timing",
        "test_h": "Then you practise for TCF&nbsp;Canada",
        "test_p": "Once your French is strong enough, you practise listening and reading that get harder as you go, "
                  "writing to word limits, and the three&#8209;part speaking interview under real timing.",
        "marked": "Writing is marked for task completion, coherence, vocabulary and grammar. Speaking is rehearsed live, with corrections.",
    },
    "french-online-coaching": {
        "prep": "TEF, TCF or DELF preparation",
        "then": "practice for the test you choose, on the real task types and timing",
        "test_h": "Then you practise for your test",
        "test_p": "Once your French is strong enough, classes move to the exact tasks and timing of the test you choose: "
                  "TEF Canada, TCF Canada or DELF. We help you pick one in your free class.",
        "marked": "Your trainer marks against the criteria examiners use, so you know what is costing you marks.",
    },
    "online-french-classes": {
        "prep": "TEF, TCF or DELF preparation",
        "then": "test practice if you are taking DELF, TEF Canada or TCF Canada",
        "test_h": "Then you use it for your own goal",
        "test_p": "Everyday French, work, study or travel: your trainer plans your classes around it. "
                  "Taking DELF, TEF Canada or TCF Canada? You practise the real tasks and timing too.",
        "marked": "You are corrected in every class, on your own speaking and writing. For a test, your trainer marks "
                  "against the criteria examiners use.",
        "full_who": "Best if you are a complete beginner and want to go all the way from A1 to B2.",
        "full_next": "Your free class comes first. Your {trainer} checks your level and plans classes around your goal.",
    },
    "french-tutor-tef-tcf-canada": {
        "trainer": "tutor",
        "prep": "TEF, TCF or DELF preparation",
        "then": "TEF Canada or TCF Canada practice on the real task types and timing",
        "test_h": "Then you practise for TEF&nbsp;Canada or TCF&nbsp;Canada",
        "test_p": "Once your French is strong enough, you practise the tasks of the test you choose. "
                  "Your tutor corrects your speaking and writing in class.",
        "marked": "Your tutor marks against the criteria examiners use, so you know what is costing you marks.",
    },
}

CSS = """<style id="fees-css">
/* #fees: three rich choices */
#fees .in{margin:-6px 0 34px;max-width:44em;font-size:1.05rem;line-height:1.6}
#fees h3{margin:0;font:800 1.32rem/1.25 var(--f-head);color:var(--ink);letter-spacing:-.015em}
#fees p{margin:0}
#fees dl,#fees dl div,#fees dt,#fees dd{margin:0}
#fees dl{grid-template-columns:minmax(0,1fr)}
#fees dt{font:700 1rem/1.4 var(--f-head);color:var(--ink)}
#fees dd{line-height:1.55;color:var(--ink-2)}
#fees ul{list-style:none;margin:0;padding:0}
#fees .px{white-space:nowrap}
/* phone only: all three prices on one screen */
#fees .f3-go{display:grid;margin:-10px 0 38px;border-bottom:1px solid var(--line)}
#fees .f3-go a{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:50px;border:0;border-top:1px solid var(--line);color:var(--ink);text-decoration:none}
#fees .f3-go span:not(.px){color:var(--blue);font-weight:600}
#fees .f3-go b{font:700 1.02rem/1.3 var(--f-head);white-space:nowrap}
#fees .f3 article{scroll-margin-top:calc(var(--nav-h) + 28px)}
/* phone: the timing line is not repeated in boxes two and three */
@media(max-width:640px){#fees #fee-two .f3-more>div:nth-child(3),#fees #fee-level .f3-more>div:nth-child(3){display:none}}
#fees .f3-ask .btn svg{width:22px;height:22px;flex:none;margin-right:9px}
/* the level path: a tap-to-open line on phones, always open on computers */
#fees .f3-lv details{border:0;margin:0;padding:0;background:none}
#fees .f3-lv summary{list-style:none;padding:0;min-height:0;display:block;pointer-events:none}#fees .f3-lv summary::-webkit-details-marker{display:none}#fees .f3-lv summary::after{display:none}
@media(max-width:640px){#fees .f3-lv summary{position:relative;display:flex;align-items:center;min-height:64px;padding:8px 40px 8px 0;border:solid var(--line);border-width:1px 0;cursor:pointer;pointer-events:auto}#fees .f3-lv summary h3{font-size:1.12rem}#fees .f3-lv summary::before{content:"+";position:absolute;right:8px;font:400 1.7rem/1 var(--f-head);color:var(--blue)}#fees .f3-lv details[open] summary::before{content:"−"}#fees .f3-lv .f3-end{margin-top:20px}#fees .f3-lv details[open]+script+.f3-end{margin-top:0}}
/* the three boxes */
#fees .f3{display:grid;gap:18px}
#fees .f3 article{position:relative;display:grid;grid-template-columns:minmax(0,1fr);row-gap:22px;padding:26px 20px 20px;border:1px solid var(--line-2);border-radius:18px;background:#fff}
#fees .f3 .f3-main{border:2px solid var(--blue);padding:29px 19px 19px}
#fees .f3-tag{position:absolute;top:-15px;left:18px;padding:5px 13px;border-radius:99px;background:#E8F6EE;color:#0B5F31;font:700 .95rem/1.25 var(--f-body);box-shadow:0 0 0 3px #fff}
#fees .f3-pay{display:grid;grid-template-columns:minmax(0,1fr);row-gap:18px}
#fees .f3-who{margin:7px 0 0;line-height:1.5}
#fees .f3-n{font:800 2.3rem/1.05 var(--f-head);color:var(--blue);letter-spacing:-.03em}
#fees .f3-n small{font:700 1.15rem/1 var(--f-head);color:var(--ink-2);letter-spacing:0;white-space:nowrap}
#fees .f3-n+p{margin:6px 0 0;font-size:1rem;line-height:1.4;color:var(--muted)}
/* which levels one payment covers */
#fees .f3-bar{display:flex;gap:6px;margin:14px 0 0}
#fees .f3-bar span{flex:1 1 0;display:flex;border-radius:9px;background:var(--blue-lt)}
#fees .f3-bar span.x2{flex-grow:2;flex-basis:6px}#fees .f3-bar span.x4{flex-grow:4}
#fees .f3-bar i{flex:1 1 0;padding:8px 0;font:700 1rem/1.25 var(--f-head);font-style:normal;text-align:center;color:var(--blue)}
/* pay now, pay in total */
#fees .f3-sum{display:block}
#fees .f3-sum div{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:10px 0;border-top:1px solid var(--line)}
#fees .f3-sum dt{font:400 1rem/1.4 var(--f-body);color:var(--ink-2)}
#fees .f3-sum dd{font:800 1.08rem/1.3 var(--f-head);color:var(--ink)}
#fees .f3-sum+p{padding:10px 0 0;border-top:1px solid var(--line);font-size:.96rem;line-height:1.45;color:#0B5F31;font-weight:600}
/* the details */
#fees .f3-more{display:grid;row-gap:18px;padding:20px 0 0;border-top:1px solid var(--line-2)}
#fees .f3-more dt{margin:0 0 3px}
#fees .tk li{position:relative;margin:0;padding:0 0 0 27px;line-height:1.5}
#fees .tk li+li{margin-top:7px}
#fees .tk li::before,#fees .f3-all dt::before{content:"";position:absolute;left:4px;top:.34em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg);background:none}
#fees .btn{display:flex;width:100%;min-width:0;min-height:54px;margin:0;padding:0 16px;font-size:1.04rem;border-radius:12px;box-shadow:none;text-decoration:none}
#fees .f3-line{background:#fff;color:var(--blue);border:1.5px solid var(--blue)}#fees .f3-line:hover{background:var(--blue-lt)}
/* help choosing */
#fees .f3-ask{display:grid;gap:12px;justify-items:center;margin:26px 0 0;text-align:center}
#fees .f3-ask p{font-size:1.05rem}
#fees .f3-ask .btn{font-size:1.18rem}/* large bold text keeps white on green readable */
/* the same in all three */
#fees .f3-all{margin:52px 0 0}
#fees .f3-all>p,#fees .f3-lv>p{margin:6px 0 0;max-width:44em}
#fees .f3-all dl{display:grid;gap:20px;margin:22px 0 0}
#fees .f3-all dl div{position:relative;padding:0 0 0 30px}
#fees .f3-all dt{margin:0 0 2px;font-size:1.05rem}
#fees .f3-all dt::before{top:.3em}
/* the four levels */
#fees .f3-lv{margin:52px 0 0}
#fees .f3-lv ol{list-style:none;margin:24px 0 0;padding:0}
#fees .f3-lv li{position:relative;margin:0;padding:0 0 24px 68px;line-height:1.55}
#fees .f3-lv li::before{content:"";position:absolute;left:23px;top:0;bottom:0;width:2px;background:var(--line-2)}
#fees .f3-lv li b{position:absolute;left:0;top:0;width:48px;height:48px;display:grid;place-items:center;border-radius:50%;background:var(--blue);color:#fff;font:800 1.05rem/1 var(--f-head);box-shadow:0 0 0 5px #fff}
#fees .f3-lv li span{display:block;font:700 1.05rem/1.35 var(--f-head);color:var(--ink);margin:0 0 2px}
#fees .f3-end{padding:20px;border-radius:16px;background:var(--blue-lt)}
#fees .f3-end b{display:block;text-wrap:balance;margin:0 0 4px;font:700 1.08rem/1.35 var(--f-head);color:var(--ink)}
#fees .f3-end p{color:var(--ink-2)}

@media(min-width:641px){
#fees .f3-go{display:none}
#fees .f3-all dl{grid-template-columns:1fr 1fr;gap:26px 32px}
#fees .f3-ask{grid-template-columns:auto auto;justify-content:center;align-items:center;gap:20px;text-align:left}
#fees .f3-ask .btn{width:auto;padding:0 26px}
}
/* tablet: one box per row, money on the left, detail on the right */
@media(min-width:641px) and (max-width:999px){
#fees .f3 article{grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:36px;padding:32px 28px 28px}
#fees .f3 .f3-main{padding:33px 27px 27px}
#fees .f3-pay{align-content:start}
#fees .f3-more{padding:0;border:0;align-content:start}
#fees .f3 .btn{grid-column:1/-1}
}
/* computer: three boxes, every row lines up */
@media(min-width:1000px){
#fees .in{margin-bottom:44px;font-size:1.1rem}
#fees .f3{grid-template-columns:minmax(0,1.14fr) minmax(0,1fr) minmax(0,1fr);gap:20px}
#fees .f3 article{display:flex;flex-direction:column;gap:24px;padding:32px 24px 24px}
#fees .f3 .f3-main{padding:31px 25px 23px}
#fees .f3 .btn{margin-top:auto}
#fees .f3-n{font-size:2.35rem;line-height:2.9rem}#fees .f3-main .f3-n{font-size:2.8rem}
#fees .f3-ask{margin-top:32px}
#fees .f3-all,#fees .f3-lv{margin-top:72px}
#fees .f3-all h3,#fees .f3-lv h3{font-size:1.5rem}
#fees .f3-all dl{grid-template-columns:repeat(3,minmax(0,1fr));gap:34px 44px;margin-top:28px}
#fees .f3-lv ol{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:30px}
#fees .f3-lv li{padding:64px 30px 0 0}
#fees .f3-lv li::before{left:0;right:0;top:23px;bottom:auto;width:auto;height:2px}
#fees .f3-lv li:last-child::before{right:auto;width:48px}
#fees .f3-end{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2.1fr);gap:32px;align-items:center;margin-top:36px;padding:26px 30px}#fees .f3-end b{margin:0;font-size:1.2rem}#fees .f3-end p{max-width:none}
@supports (grid-template-rows:subgrid){
#fees .f3{grid-template-rows:repeat(8,auto);row-gap:0}
#fees .f3 article{display:grid;grid-row:1/-1;grid-template-rows:subgrid;row-gap:22px}
#fees .f3-pay{grid-row:span 3;display:grid;grid-template-rows:subgrid;row-gap:22px}
#fees .f3-more{grid-row:span 4;display:grid;grid-template-rows:subgrid;row-gap:20px}
#fees .f3 .btn{align-self:end}
}
}
</style>
"""


def choice(cls, tag, title, who, price, note, bar, start, total_label, total, foot, rows, btn):
    segs = "".join(
        f'<span class="x{len(g)}">' + "".join(f"<i>{x}</i>" for x in g) + "</span>" for g in bar
    )
    details = "\n".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)
    return f"""<article{cls}>
<div class="f3-pay">
<div>{tag}<h3>{title}</h3><p class="f3-who">{who}</p></div>
<div><p class="f3-n">{price}</p><p>{note}</p><div class="f3-bar" aria-hidden="true">{segs}</div></div>
<div><dl class="f3-sum"><div><dt>You pay to start</dt><dd>{start}</dd></div><div><dt>{total_label}</dt><dd>{total}</dd></div></dl><p>{foot}</p></div>
</div>
<dl class="f3-more">
{details}
</dl>
<a class="btn {btn}" href="#enquiry">Book a free class</a>
</article>"""


def ticks(*items):
    return '<ul class="tk">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def section(page, wa_href, wa_cta, icon):
    w = {**BASE, **PAGES[page]}
    t = w["trainer"]
    full = choice(
        ' class="f3-main" id="fee-full"', '<span class="f3-tag">Best value</span>',
        "Full programme: A1 to B2", w["full_who"],
        px(FULL), "one-time payment for all four levels",
        [["A1", "A2", "B1", "B2"]],
        px(FULL), "In total", px(FULL),
        f"{px(SAVE_FULL)} less than level by level",
        [
            ("What you learn", f"All four levels, taught in order. Then {w['then']}."),
            ("What is included", ticks("A1, A2, B1 and B2, one-to-one", w["prep"], "A pace customised to you")),
            ("How long it takes", "About 6 months from zero, in our experience. It is shorter if you already know some French."),
            ("What happens next", w["full_next"].format(trainer=t)),
        ],
        "btn-primary",
    )
    two = choice(
        ' id="fee-two"', "", "Two instalments",
        "Best if you want the full programme but would like to split the cost.",
        px(HALF) + " <small>× 2</small>", "first A1 + A2, then B1 + B2",
        [["A1", "A2"], ["B1", "B2"]],
        px(HALF), "In total", px(TWO_TOTAL),
        f"{px(SAVE_TWO)} less than level by level",
        [
            ("What you learn", "A1 and A2 first, for everyday French. Then B1 and B2, for opinions and longer texts."),
            ("What is included", ticks("Same one-to-one classes", w["same_prep"], "Same customised pace")),
            ("How long it takes", "The same: about 6 months from zero, or customised to you."),
            ("What happens next", "Your free class comes first. Then you start A1 and A2, and pay for the second half when you reach it."),
        ],
        "f3-line",
    )
    level = choice(
        ' id="fee-level"', "", "Level by level",
        "Best if you already know some French, or want to try one level first.",
        px(LEVEL), "per level: A1, A2, B1 or B2",
        [["A1"], ["A2"], ["B1"], ["B2"]],
        px(LEVEL), "If you take all four", px(LEVEL_TOTAL),
        "Pay only for the levels you take",
        [
            ("What you learn", "One level at a time, with grammar, vocabulary, listening and reading taught in order."),
            ("What is included", ticks("One full level, one-to-one", "Join at your current level", "Pay for one level at a time")),
            ("How long it takes", f"It depends on your level. Your {t} gives you your own estimate in the free class."),
            ("What happens next", f"Your free class comes first. Your {t} checks your level, and you join at that level."),
        ],
        "f3-line",
    )
    shared = [
        ("A free demo class first", f"A live class where a {t} checks your level and asks about your goal."),
        ("Always one-to-one", f"Just you and your {t}. The whole class is spent on your French."),
        ("Classes at any time of day", "You choose the times. Most students study about 4 to 5 hours a week."),
        ("Every class recorded", "Go back over a lesson when you revise, or catch up if you miss one."),
        ("Marked writing and speaking", w["marked"]),
        (f"Samuel or Ritika as your {t}", "Samuel is a native French speaker with 6 years of experience. Ritika has C1-level French and 7 years of experience."),
    ]
    levels = [
        ("A1", "Beginner", "Introduce yourself, ask and answer simple questions, and use everyday phrases when people speak slowly."),
        ("A2", "Elementary", "Talk about your family, work and routine. Shop, order and handle simple everyday exchanges."),
        ("B1", "Intermediate", "Deal with most travel situations, describe experiences and plans, and give short reasons for your opinions."),
        ("B2", "Upper intermediate", "Follow the main ideas of complex texts, talk fluently with native speakers and write clear, detailed texts."),
    ]
    shared_html = "\n".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in shared)
    levels_html = "\n".join(f"<li><b>{a}</b><span>{n}</span>{d}</li>" for a, n, d in levels)
    levels_block = "" if page == "online-french-classes" else f"<details open id=\"fee-levels\"><summary><h3>What you can do at the end of each level</h3></summary>\n<ol>\n{levels_html}\n</ol>\n</details>\n<script>if(innerWidth<641)document.getElementById('fee-levels').open=false</script>\n"
    return f"""<section class="co" id="fees" aria-labelledby="fees-h">
<h2 id="fees-h">French course fees in 2027: full programme, instalments or level by level</h2>
<p class="in">One French programme in four levels: A1, A2, B1 and B2. Every class is live and one-to-one, whichever way you pay.</p>
<nav class="f3-go" aria-label="Go to a choice">
<a href="#fee-full"><span>Full programme</span><b>{px(FULL)}</b></a>
<a href="#fee-two"><span>Two instalments</span><b>{px(HALF)} × 2</b></a>
<a href="#fee-level"><span>Level by level</span><b>{px(LEVEL)} each</b></a>
</nav>
<div class="f3">
{full}
{two}
{level}
</div>
<div class="f3-ask"><p>Not sure which one fits you?</p><a class="btn c-wa" href="{wa_href}" target="_blank" rel="noopener" data-cta="{wa_cta}">{icon}Ask us on WhatsApp</a></div>
<div class="f3-all">
<h3>You get all of this with every choice</h3>
<dl>
{shared_html}
</dl>
</div>
<div class="f3-lv">
{levels_block}<div class="f3-end"><b>{w['test_h']}</b><p>{w['test_p']}</p></div>
</div>
</section>"""


SECTION_RE = re.compile(r'<section\b[^>]*\bid="fees"[^>]*>.*?</section>', re.S)
STYLE_RE = re.compile(r'<style id="fees-css">.*?</style>\n?', re.S)
WA_RE = re.compile(r'<a\b[^>]*href="(https://wa\.me/[^"]+)"[^>]*data-cta="([^"]+)"')


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 -I section.py <site folder>")
    root = Path(sys.argv[1])
    todo = []
    for page in PAGES:
        f = root / page / "index.html"
        s = f.read_text(encoding="utf-8")
        found = SECTION_RE.findall(s)
        if len(found) != 1:
            sys.exit(f"{page}: expected one #fees section, found {len(found)}")
        wa = WA_RE.search(found[0])
        if not wa:
            sys.exit(f"{page}: WhatsApp link not found in #fees")
        ic = re.search(r'<a class="btn c-wa"[^>]*>(<svg.*?</svg>)', s, re.S)
        new = section(page, wa.group(1), wa.group(2), ic.group(1) if ic else "")
        s = STYLE_RE.sub("", s)
        s = SECTION_RE.sub(lambda _: new, s)
        if s.count("</head>") != 1:
            sys.exit(f"{page}: expected one </head>")
        s = s.replace("</head>", CSS + "</head>")
        todo.append((f, s))
    for f, s in todo:
        f.write_text(s, encoding="utf-8")
        print("updated", f)


if __name__ == "__main__":
    main()
