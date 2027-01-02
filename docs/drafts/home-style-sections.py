"""Homepage-style trainer profiles and pricing on the PTE and CELPIP pages.
Only the two CELPIP pages are changed (owner: just make CELPIP live). PTE and French are previews: they need the extra word --pte or --french.
Headings, prices, WhatsApp links and facts come from each page as it is now; only layout and profile wording change.
Run: python3 -I home-style-sections.py <site root>. Running it twice changes nothing."""
import re, sys
R=sys.argv[1].rstrip('/')
WA='<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.300-.7-2.800-1.100-4.500-3.900-4.700-4.100-.1-.2-1.100-1.500-1.100-2.800s.7-2 .9-2.300c.3-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.3.4-.4.5c-.1.1-.3.3-.1.6.2.3.7 1.200 1.600 1.900 1.100 1 2 1.300 2.300 1.400.3.1.5.1.6-.1l.9-1.100c.2-.3.4-.2.6-.1l1.900.9c.3.100.5.200.5.300.100.100.100.600-.100 1.200z"/></svg>'
CSS=r'''<style id="hs-css">
@P,@T{--hw:min(1140px,calc(100vw - 40px));width:var(--hw);max-width:none;margin:64px 0 64px calc(50% - var(--hw)/2);scroll-margin-top:90px}
@P{background:#F6F8FC;box-shadow:0 0 0 100vmax #F6F8FC;clip-path:inset(0 -100vmax);padding:64px 0}
@P .hs-h,@T .hs-h{max-width:760px;margin:0 auto 30px;text-align:center}
@P .hs-e,@T .hs-e{display:block;margin:0 0 10px;font:800 .875rem/1.3 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--blue)}
@P h2,@T h2{margin:0;padding:0;border:0;font:800 clamp(1.6rem,4.2vw,2.35rem)/1.18 var(--f-head);letter-spacing:-.025em;color:var(--ink);text-wrap:balance;scroll-margin-top:118px}
@P .hs-h p,@T .hs-h p{max-width:none;margin:14px auto 0;font-size:1.05rem;line-height:1.6;color:var(--muted);text-wrap:pretty}
@P .hs-n{max-width:min(820px,100%);text-wrap:balance;margin:0 auto 20px;padding:12px 18px;border:1px solid #DBEAFE;border-radius:12px;background:#EFF6FF;text-align:center;font-size:1rem;line-height:1.5;color:#0F172A}
@P .hs-n a{font-weight:700;color:var(--blue);white-space:nowrap;text-decoration:none;border:0}
@P .px{font:inherit;color:inherit;margin:0;white-space:nowrap}
@P .btn{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-width:0;min-height:50px;margin:0;padding:0 12px;border-radius:12px;box-shadow:none;font-size:1rem;text-decoration:none}
@P .g{background:#108545;color:#fff}@P .g:hover{background:#0E733C}
@P .b{background:var(--blue);color:#fff}@P .b:hover{background:var(--blue-dk)}
@P .o{background:#fff;color:var(--blue);border:1.5px solid var(--blue)}@P .o:hover{background:var(--blue-lt)}
@P .btn svg{flex:0 0 20px}
@P .pill,@T .pill{display:inline-block;border-radius:999px;background:var(--blue);color:#fff;font:800 .8rem/1.2 var(--f-head);letter-spacing:.04em;padding:6px 11px}
@P .save{color:#0B5F31;font-weight:600}
@P small{font:500 .9rem/1.3 var(--f-body);color:var(--muted);letter-spacing:0}
/* phone: three boxes */
@P .bx{display:grid;gap:16px}
@P .bx article{position:relative;display:flex;flex-direction:column;border:1px solid var(--line-2);border-radius:18px;background:#fff;padding:24px 22px}
@P .bx article.top{border:2px solid var(--blue);background:linear-gradient(180deg,#F3F7FF,#fff 45%);box-shadow:0 10px 28px rgba(26,86,219,.12)}
@P .bx .pill{align-self:flex-start;margin:0 0 12px}
@P .bx h3{margin:0;font:800 1.3rem/1.25 var(--f-head);color:var(--ink)}
@P .bx article>p{margin:3px 0 14px;font-size:1rem;line-height:1.45;color:var(--muted)}
@P .bx .pr{margin:0;font:800 2rem/1.1 var(--f-head);letter-spacing:-.02em;color:var(--blue)}
@P .bx .pn{margin:5px 0 16px;padding:0 0 16px;border-bottom:1px solid var(--line);font-size:1rem;line-height:1.45;color:var(--ink-2)}
@P .bx .pn strong{color:var(--ink)}
@P .bx ul,@T ul{list-style:none;margin:0 0 20px;padding:0;display:grid;gap:10px}
@P .bx li,@T li{position:relative;margin:0;padding:0 0 0 26px;font-size:1rem;line-height:1.45;color:var(--ink-2)}
@P .bx li::before,@T li::before{content:"";position:absolute;left:3px;top:.34em;width:6px;height:11px;background:none;border:solid #128C4A;border-width:0 2.4px 2.4px 0;border-radius:0;transform:rotate(43deg)}
@P .bx .btn{margin-top:auto}
@P .ft{max-width:760px;margin:22px auto 0;text-align:center;font-size:1rem;line-height:1.55;color:var(--ink-2)}
@P table{display:none}
/* computer: one comparison table */
@media(min-width:900px){
@P{padding:76px 0}
@P .bx{display:none}
@P table{display:table;width:100%;margin:0;border:1px solid var(--line-2);border-collapse:separate;border-spacing:0;border-radius:20px;overflow:hidden;background:#fff;table-layout:fixed;font-size:1rem;color:var(--ink-2)}
@P th,@P td{padding:13px 22px;border:0;border-top:1px solid var(--line);background:none;text-align:left;vertical-align:middle;font-weight:400;font-size:1rem;line-height:1.42;color:var(--ink-2)}
@P thead td,@P thead th{border-top:0;padding-top:28px;padding-bottom:24px;vertical-align:bottom}
@P thead td{width:20%;padding-left:28px;font:800 1.15rem/1.3 var(--f-head);color:var(--ink)}
@P tbody th{padding-left:28px;font-size:.96rem;font-weight:500;color:var(--muted)}
@P tbody tr:last-child>*{padding-bottom:20px}
@P th:nth-child(2),@P td:nth-child(2){background:#F3F7FF}
@P tbody td:nth-child(2){font-weight:500;color:var(--ink)}
@P thead .pill{margin:0 0 12px}
@P .nm{display:block;font:800 1.32rem/1.25 var(--f-head);color:var(--ink)}
@P .sb{display:block;margin:3px 0 12px;font-size:.95rem;line-height:1.4;color:var(--muted)}
@P .pt{display:block;margin:0 0 4px;font:800 1.95rem/1.1 var(--f-head);letter-spacing:-.02em;color:var(--blue)}
@P .pu{display:block;margin:0 0 16px;font-size:.95rem;line-height:1.4;color:var(--ink-2)}
@P td.no{color:#64748B;font-weight:400}@P td b{font-weight:600;color:#0B5F31}
}
/* trainers */
@T .hs-tg{display:flex;gap:14px;margin:0 -20px;padding:4px 20px 14px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 20px;overscroll-behavior-x:contain}
@T .hs-tg>article{flex:0 0 86%;scroll-snap-align:start}
@T .hs-tg.one>article{flex-basis:100%}
@T article{position:relative;display:flex;flex-direction:column;min-width:0;border:1px solid var(--line-2);border-radius:20px;background:#fff;padding:24px 22px;box-shadow:0 1px 3px rgba(11,27,51,.06)}
@T article.top{border:2px solid var(--blue);background:linear-gradient(180deg,#EEF3FF 0%,#fff 46%);box-shadow:0 10px 28px rgba(26,86,219,.13)}
@T .hd{display:flex;align-items:center;gap:16px;margin:0 0 16px}
@T .hd picture{flex:0 0 92px;width:92px;height:92px;border-radius:50%;overflow:hidden;background:#EEF3FF;margin:0}
@T .hd img{display:block;width:100%;height:100%;max-width:none;margin:0;border:0;border-radius:50%;object-fit:cover}
@T h3{margin:0;font:800 1.4rem/1.2 var(--f-head);color:var(--ink);letter-spacing:-.01em}
@T .ro{margin:4px 0 0;font-size:.95rem;font-weight:600;line-height:1.4;color:var(--blue)}
@T .st{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px;margin:0 0 16px}
@T .st span{display:block;border:1px solid #DBE5FB;border-radius:14px;background:#F3F7FF;padding:12px 14px;font-size:.94rem;line-height:1.35;color:var(--ink-2)}
@T .st b{display:block;font:800 1.5rem/1.15 var(--f-head);letter-spacing:-.02em;color:var(--blue)}
@T .te{margin:0 0 12px;font-size:.94rem;line-height:1.45;color:var(--muted)}@T .te b{color:var(--ink);font-weight:700}
@T .bi{margin:0 0 16px;font-size:1.02rem;line-height:1.55;color:var(--ink-2)}
@T h4{margin:0 0 9px;font:800 1rem/1.3 var(--f-head);color:var(--ink)}
@T ul{margin-bottom:16px}
@T .be{margin:auto 0 16px;padding:12px 14px;border-radius:12px;background:#E7F5EC;font-size:.98rem;line-height:1.45;color:#0B5F31}
@T .btn{display:flex;align-items:center;justify-content:center;width:100%;min-width:0;min-height:50px;margin:0;padding:0 10px;border-radius:12px;box-shadow:none;border:1.5px solid var(--blue);background:#fff;color:var(--blue);font-size:1rem;text-decoration:none}
@T .btn:hover{background:var(--blue);color:#fff}
@media(min-width:900px){
@T .hs-tg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin:0;padding:0;overflow:visible}
@T .hs-tg.two{grid-template-columns:repeat(2,minmax(0,1fr));max-width:980px;margin:0 auto}
@T .hs-tg.one{grid-template-columns:minmax(0,1fr);max-width:640px;margin:0 auto}
@T article{padding:28px 26px}
@T .hd picture{flex-basis:104px;width:104px;height:104px}
}
@media(min-width:900px) and (max-width:1139px){
@P th,@P td{padding-left:14px;padding-right:14px}
@P thead td,@P tbody th{width:17%;padding-left:18px}
@P .sb,@P .pu{min-height:2.8em}
@P .pt small{display:block;margin-top:3px}
}
@media(min-width:640px) and (max-width:899px){@T .hs-tg>article{flex-basis:44%}@T .hs-tg.two>article{flex-basis:calc(50% - 7px)}}
@media(max-width:899px){@T .hs-tg{padding-bottom:40px;margin-bottom:-26px}@P .btn,@T .btn{scroll-margin-bottom:110px;scroll-margin-left:44px;scroll-margin-right:44px}}
</style>
'''.replace('@P','.hsp.hsp.hsp').replace('@T','.hst.hst.hst')

# ---------- trainers ----------
def pic(n,alt): return f'<picture><source srcset="/assets/img/{n}-240.webp 1x, /assets/img/{n}-480.webp 2x" type="image/webp"><img src="/assets/img/{n}-240.jpg" alt="{alt}" width="104" height="104" loading="lazy"></picture>'
def card(n,role,stats,teaches,bio,does,best,cta,top=0):
    N=n.capitalize()
    return (f'<article{" class=top" if top else ""}><div class="hd">{pic(n,N+", trainer at PrepEve")}<div><h3>{N}</h3><p class="ro">{role}</p></div></div>'
      f'<div class="st">{"".join(f"<span><b>{a}</b>{b}</span>" for a,b in stats)}</div><p class="te"><b>Teaches:</b> {teaches}</p><p class="bi">{nb(bio)}</p>'
      f'<h4>You work on</h4><ul>{"".join(f"<li>{x}</li>" for x in does)}</ul><p class="be"><b>Best for you if</b> {best}</p><a class="btn" href="#enquiry" data-cta="{cta}-trainer-{n}">Book a free class</a></article>').replace('class=top','class="top"')
ALL5='IELTS, PTE, CELPIP, TOEFL and Duolingo'; E3='IELTS, PTE and CELPIP'
FND=[('15,000+','students trained')]; J=[('14 years','of experience')]; A=[('10 years','of experience')]
def eng(kind,cta,rcic,two):
    both=cta in('pte','pte-coaching','pte-coaching-uae')  # pages that teach PTE Academic and PTE Core
    c='Regulated Canadian Immigration Consultant'
    if kind=='celpip':
        S=('Founder and CELPIP trainer','Sanjita founded PrepEve, still teaches, and is a '+c+'. Your plan starts with the CLB level your PR or visa route needs in each skill.',
           ('Your CLB target for each of the four skills','Which CELPIP part to fix first','A plan that fits your PR goal'),'you need a set CLB level and do not know where to start.')
        Je=('CELPIP trainer, Writing and speaking practice','Jennifer marks your email and survey response and shows you exactly what to change. You practise speaking 1-on-1, and every doubt gets a clear explanation, also on WhatsApp.',
           ('Email: the right tone for the reader','Survey response: a clear opinion with reasons','1-on-1 speaking practice with feedback'),'your Writing level is stuck and you do not know why.')
        As=('CELPIP trainer, Reading and Speaking specialist','Ashna brings extensive teaching and academic leadership experience. You learn a clear strategy for each task, get personalised feedback on your own answers, and build fluency and confidence.',
           ('Reading: find the answer faster','Speaking: fill the time without long pauses','Confidence at the microphone'),'you run out of time in Reading or go blank when you speak.')
    elif kind=='core':
        S=('Founder and PTE trainer','Sanjita founded PrepEve, is a '+c+', and is one of the highest-rated trainers in our student reviews. Your plan starts with the CLB level your PR route needs.',
           ('The PTE Core score you need for your CLB level','Which skill to fix first','A plan that fits your PR goal'),'you need a CLB level for Canada PR and want a clear plan.')
        Je=('PTE Core trainer, Writing and speaking practice','Jennifer marks your emails and summaries, runs your 1-on-1 speaking practice, and explains each mistake until it is clear. Stuck between classes? Send your doubt on WhatsApp.',
           ('Write Email: every point covered, right tone','Summarize Written Text: clear and complete','1-on-1 speaking practice with feedback'),'your emails or summaries lose marks and you do not know why.')
        As=('PTE Core trainer, Reading and Speaking specialist','Ashna brings extensive teaching and academic leadership experience. You learn exam strategies for Reading and Speaking, get personalised feedback, and build fluency and confidence.',
           ('Read Aloud: steady pace, no long pauses','Describe Image: main point first','Reading: finish the questions in time'),'you know the answer but pause or freeze when you speak.')
    else:
        S=('Founder and PTE trainer',('Sanjita founded PrepEve, is a '+c+', and is one of the highest-rated trainers in our student reviews.' if rcic else 'Sanjita founded PrepEve and still teaches.')+' Your plan starts with the score you need in each skill.'+('' if rcic else ' It then works on the tasks that cost you marks.'),
           ('Your target score in all four PTE skills','The tasks that cost you the most marks','A plan that puts weak skills first'),'you need a set score and do not know what to practise first.')
        Je=('PTE trainer, Writing and speaking practice',f'Jennifer marks your {"essays, emails" if both else "essays"} and summaries, runs your 1-on-1 speaking practice, and explains each mistake until it is clear. Stuck between classes? Send your doubt on WhatsApp.',
           ('Essays and emails: clear structure, right tone' if both else 'Write Essay: clear structure, on topic','Summarize Written Text: short, clear and complete','1-on-1 speaking practice with feedback'),'your Writing score is stuck and nobody has told you why.')
        As=('PTE trainer, Reading and Speaking specialist','Ashna brings extensive teaching and academic leadership experience. You learn exam strategies for Reading and Speaking, get personalised feedback, and build fluency and confidence.',
           ('Read Aloud: steady pace, no long pauses','Describe Image: main point first','Reading: finish the questions in time'),'you pause, restart or run out of time.')
    out=[] if two else [card('sanjita',S[0],FND+([('RCIC','licence R710792')] if rcic else []),ALL5,*S[1:],cta,1)]
    return out+[card('jennifer',Je[0],J,ALL5,*Je[1:],cta),card('ashna',As[0],A,E3,*As[1:],cta)]
def tsec(hid,h2,sub,cards,eye):
    k={1:' one',2:' two'}.get(len(cards),'')
    return f'<section class="hst" aria-labelledby="{hid}">\n<div class="hs-h"><span class="hs-e">{eye}</span><h2 id="{hid}">{h2}</h2><p>{sub}</p></div>\n<div class="hs-tg{k}" role="group" aria-label="Trainers">\n'+'\n'.join(cards)+'\n</div>\n<script>document.querySelector(".hs-tg").addEventListener("focusin",function(e){var a=e.target.closest("article");if(a&&this.scrollWidth>this.clientWidth)this.scrollTo({left:a.offsetLeft-this.offsetLeft-20})})</script>\n</section>'
FR={'samuel':('Native French speaker, fluent in English',[('6 years','of teaching French'),('A1 to C1','levels taught')],'DELF, TEF Canada and TCF Canada'),
    'ritika':('TEF and TCF Canada specialist',[('7 years','of teaching French'),('C1','level of French')],'TEF Canada and TCF Canada, in all four skills')}

# ---------- pricing ----------
NO='Not included'
def nb(s): return s.replace('1-on-1','<span style="white-space:nowrap">1-on-1</span>')
def psec(o):
    """o: id,hid,h2,sub,eye,note,cols[(name,sub,price,unit,pill,btn)],rows[(label,a,b,c)],lists[3],foot"""
    th=''.join(f'<th scope="col">{f"<span class=pill>{p}</span>" if p else ""}<span class="nm">{n}</span><span class="sb">{s}</span><span class="pt">{pr}</span><span class="pu">{u}</span>{b}</th>' for n,s,pr,u,p,b in o['cols'])
    tr=''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td{" class=no" if c==NO else ""}>{c}</td>' for c in r[1:])+'</tr>' for r in o['rows'])
    bx=''.join(f'<article{" class=top" if i==0 else ""}>{f"<span class=pill>{p}</span>" if p else ""}<h3>{n}</h3><p>{s}</p><div class="pr">{pr}</div><div class="pn">{u}</div><ul>{"".join(f"<li>{x}</li>" for x in l)}</ul>{b}</article>\n' for i,((n,s,pr,u,p,b),l) in enumerate(zip(o['cols'],o['lists'])))
    t=(f'<section class="hsp" {o["id"]}aria-labelledby="{o["hid"]}">\n<div class="hs-h"><span class="hs-e">{o["eye"]}</span><h2 id="{o["hid"]}">{o["h2"]}</h2>'+(f'<p>{nb(o["sub"])}</p>' if o['sub'] else '')+f'</div>\n<p class="hs-n">{o["note"]}</p>\n<div class="bx">\n{bx}</div>\n<table><thead><tr><td>{o["cmp"]}</td>{th}</tr></thead><tbody>{tr}</tbody></table>\n'+(f'<p class="ft">{o["foot"]}</p>\n' if o['foot'] else '')+'</section>')
    return t.replace('class=pill','class="pill"').replace('class=no','class="no"').replace('class=top','class="top"')
def rd(p): return open(f'{R}/{p}/index.html',encoding='utf8').read()
def one(rx,t):
    m=re.findall(rx,t,re.S); assert len(m)==1,(rx,len(m)); return m[0]
def links(x):
    """the three WhatsApp buttons of a pricing section, by their own link and tracking name"""
    L={}
    for href,cta in re.findall(r'<a (?=[^>]*href="(https://wa\.me/[^"]+)")(?=[^>]*data-cta="([^"]+)")[^>]*>',x):
        k='sp' if re.search(r'-(sp|selfpaced)$',cta) else '10' if re.search(r'-(10|starter)$',cta) else '22' if re.search(r'-(22|complete|join)$',cta) else None
        if k: assert k not in L; L[k]=(href,cta)
    assert len(L)==3,L; return L
def wa(l,lab,c): return f'<a class="btn {c}" href="{l[0]}" target="_blank" rel="noopener" data-cta="{l[1]}">{WA}{lab}</a>'
def spans(t):
    d={}
    for s,v in re.findall(r'(<span class="px"[^>]*>(₹[\d,]+)</span>)',t): assert d.setdefault(v,s)==s,v
    return d
NOTE='Not sure which plan? <b>Your trainer recommends one in your free class.</b> <a href="#enquiry">Book my free class →</a>'
P3=('1-on-1 Complete','1-on-1 Starter','Self-Paced')
def plans(p,t,sec,kind,P,pill,meta):
    L=links(sec); inr='data-inr-only' in sec and '<small' in sec; g=lambda v:v+(' <small data-inr-only>incl. GST</small>' if inr else '')
    s='sessions'; live='live and one-to-one'
    cols=[(P3[0],'Live classes with your own trainer',g(P[0]),f'<strong>22 {s}</strong>, {live}',pill,wa(L['22'],'Join on WhatsApp','g')),
          (P3[1],'Shorter, for your weakest '+('parts' if kind=='celpip' else 'tasks'),g(P[1]),f'<strong>10 {s}</strong>, {live}','',wa(L['10'],'Join on WhatsApp','g')),
          (P3[2],'Recorded, learn on your own',g(P[2]),'<strong>One-time payment</strong>','',wa(L['sp'],'Start Self-Paced','o'))]
    if kind=='celpip':
        rows=[('Lessons','22 live sessions with your trainer','10 live sessions with your trainer','Recorded, every task type'),('Class time','Pick any class time','Pick any class time','Learn on your own'),
          ('What you study','A plan for your CLB target','Your weakest parts first','Strategies for all four parts'),('Speaking answers','Checked by your trainer','Checked by your trainer',NO),('Writing tasks','Marked by your trainer','Marked by your trainer',NO),
          ('Official CELPIP mock tests','<b>Included, reviewed with you</b>','<b>Included</b>','<b>Included</b>'),('Questions on WhatsApp','Yes','Yes','Yes'),('Self-Paced course','<b>Included</b>','<b>Included</b>','<b>Included</b>')]
        ls=(('Official CELPIP mock tests, reviewed with you','A plan built around your CLB target','Every Speaking answer checked','Every Writing task marked','WhatsApp help between classes','Pick any class time','Self-Paced course included'),
            ('Official CELPIP mock tests','Your weakest parts first','Speaking and Writing checked','WhatsApp help between classes','Pick any class time','Self-Paced course included'),('Official CELPIP mock tests','Recorded lessons on every task type','Strategies for all four parts','WhatsApp for questions'))
    else:
        mk=('Timed mock tests, reviewed with you',) if kind=='core' else ('3 PrepEve PTE mock tests with an estimated score','Timed mock tests, reviewed with you')
        rows=[('Lessons','22 live sessions with your trainer','10 live sessions with your trainer','Recorded, every task type'),('Class time','Pick any class time','Pick any class time','Learn on your own'),
          ('What you study','All four skills, weak ones first','Your weakest tasks first','Strategies for all four skills'),('Speaking recordings','Reviewed for fluency and pronunciation','Reviewed for fluency and pronunciation',NO),
          ('Mock tests','<b>3 PrepEve tests with an estimated score, plus timed mocks reviewed with you</b>','3 free PrepEve tests online','3 free PrepEve tests online') if len(mk)>1 else ('Timed mock tests','<b>Included, reviewed with you</b>','In the full course','In the full course'),('Questions on WhatsApp','Yes','Yes','Yes'),('Self-Paced course','<b>Included</b>','<b>Included</b>','<b>Included</b>')]
        ls=((*mk,'All four skills, weak ones first','Speaking recordings reviewed','WhatsApp help after class','Pick any class time','Self-Paced course included'),
            ('Your weakest tasks first','Speaking recordings reviewed','WhatsApp help after class','Pick any class time','Self-Paced course included'),('Recorded lessons on every task type','Strategies for all four skills','WhatsApp for questions'))
    return psec(dict(cols=cols,rows=rows,lists=ls,note=NOTE,eye='Courses and prices',cmp='Compare the three plans',**meta))
def french(t,sec):
    d=spans(sec); f,tw,lv,t2,t4,s1,s2=(d[v] for v in ('₹99,000','₹55,000','₹29,000','₹1,10,000','₹1,16,000','₹17,000','₹6,000'))
    arts=re.findall(r'<article.*?</article>',sec,re.S); assert len(arts)==3
    dd=lambda a,k:one(rf'<dt>{k}</dt><dd>(.*?)</dd>',a); who=lambda a:one(r'<p class="f3-who">(.*?)</p>',a); ticks=lambda a:re.findall(r'<li>(.*?)</li>',a)
    prep=ticks(arts[0])[1]; btn=lambda c:f'<a class="btn {c}" href="#enquiry">Book a free class</a>'
    cols=[('Full programme','All four levels, A1 to B2',f,'one-time payment','Best value',btn('b')),('Two instalments','The same programme, paid in two parts',tw+' <small>× 2</small>','first A1 + A2, then B1 + B2','',btn('o')),('Level by level','Pay for one level at a time',lv+' <small>per level</small>','A1, A2, B1 or B2','',btn('o'))]
    learn=[dd(a,'What you learn') for a in arts]
    rows=[('You pay to start',f,tw,lv),('Total for all four levels',f,t2,t4),('You save',f'<b>{s1} less than level by level</b>',f'<b>{s2} less than level by level</b>','Pay only for the levels you take'),
      ('What you learn',*learn),('Your pace','Customised to you','Customised to you','Join at your current level'),
      ('How long it takes','About 6 months from zero, in our experience. Shorter if you already know some French.','The same, or customised to you','It depends on your level. You get your own estimate in the free class.'),
      ('Best if',*[re.sub(r'^Best if ','',who(a)).replace('you ','You ',1) for a in arts])]
    assert 'About 6 months from zero, in our experience' in arts[0]
    ls=((f'<span class="save">{s1} less than level by level</span>','A1, A2, B1 and B2, one-to-one',prep,'A pace customised to you','About 6 months from zero, in our experience'),
        (f'<span class="save">{s2} less than level by level</span>',f'{t2} in total','Same classes, test preparation and pace','Pay the second half when you reach B1'),
        ('Pay only for the levels you take','One full level, one-to-one','Join at your current level',f'{t4} if you take all four'))
    intro=one(r'<p class="in">(.*?)</p>',sec); ask=one(r'<div class="f3-ask"><p>.*?</p>(<a .*?</a>)</div>',sec)
    top=psec(dict(id='id="fees" ',hid='fees-h',h2=one(r'<h2 id="fees-h">(.*?)</h2>',sec),sub=intro,eye='Courses and prices',note='Not sure which one fits you? <b>Your trainer checks your level in your free class.</b> <a href="#enquiry">Book my free class →</a>',cmp='Compare the three ways to pay',cols=cols,rows=rows,lists=ls,foot=''))
    i=sec.index('<div class="f3-all">'); rest=sec[i:]
    ask=ask.replace('class="btn c-wa"','class="btn c-wa" style="max-width:320px;margin:0 auto"')
    return top+'\n<section class="co hs-after" aria-label="Included with every choice">\n<div class="f3-ask"><p>Still deciding?</p>'+one(r'<div class="f3-ask"><p>.*?</p>(<a .*?</a>)</div>',sec)+'</div>\n'+rest

def sub1(t,a,b): assert t.count(a)==1,(a[:60],t.count(a)); return t.replace(a,b)
def cost(p,t):
    a,b,c=LOC[p]; cur='AUD' if 'AUD' in a else 'GBP'
    for x,y,k in (('%20Please%20share%20the%20fee%20and%20class%20times.','%20Please%20share%20the%20class%20times.',2),('I%20want%20the%20PTE%20Self-Paced%20course.%20Please%20share%20the%20price.','I%20want%20to%20start%20the%20PTE%20Self-Paced%20course.',1),
      ('It depends on the plan you pick: 22 sessions, 10 sessions or the recorded Self-Paced course. We tell you on WhatsApp, usually in 5 to 15 minutes. The first class is free.',f'At PrepEve, 22 one-to-one sessions cost {a} and 10 sessions cost {b}. Both include the recorded Self-Paced course, which costs {c} on its own. The first class is free.',2)):
        k2=t.count(x); assert k2 in (k,2*k),(p,x[:50],k2); t=t.replace(x,y)
    return t
def done(p,t):
    assert t.count('</head>')==1; t=t.replace('</head>',CSS+'</head>')
    ids=re.findall(r'\sid="([^"]+)"',re.sub(r'<(script|svg).*?</\1>','',t,flags=re.S)); dup={i for i in ids if ids.count(i)>1}; assert not dup,(p,dup)
    open(f'{R}/{p}/index.html','w',encoding='utf8').write(t)
TR=r'(<section class="trs".*?</section>)'
ENG={'celpip':('celpip',1,0),'celpip-preparation-course':('celpip',1,0),'pte':('pte',1,0),'pte-coaching':('pte',1,0),'pte-core-coaching':('core',1,0),'pte-coaching-australia':('pte',0,0),'pte-coaching-new-zealand':('pte',0,0),'pte-coaching-uae':('pte',0,0),'pte-coaching-uk':('pte',0,0)}
LOC={'pte-coaching-australia':('AUD 420','AUD 200','AUD 110'),'pte-coaching-uk':('£210','£100','£60'),'pte-coaching-uae':('AED 999','AED 469','AED 269'),'pte-coaching-new-zealand':('NZD 499','NZD 239','NZD 135')}
n=0
for p,(kind,rcic,two) in ENG.items():
    if kind!='celpip' and '--pte' not in sys.argv: continue
    t=rd(p)
    if 'id="hs-css"' in t: continue
    s=one(TR,t); sub=re.findall(r'<p class="trs-sub">(.*?)</p>',s)
    test={'celpip':'CELPIP','core':'PTE Core','pte':'PTE'}[kind]
    sub=sub[0] if sub else f'Every {test} class is one trainer and one student, at a time you choose. Your trainer checks your speaking and your writing, and your first class is free.'
    if kind=='core' or p in('pte','pte-coaching'): assert 'One of the highest-rated trainers in student reviews' in s
    if p=='celpip':  # all three trainers; the founder's photo moves up from the lower block, so no photo repeats
        x=one(r'<aside class="rcic-profile"[^>]*>\s*(<picture>.*?</picture>)',t); t=sub1(t,x,''); t=sub1(t,'<aside class="rcic-profile"','<aside class="rcic-profile" style="grid-template-columns:1fr"')
    t=sub1(t,s,tsec('trs-h',one(r'<h2 id="trs-h">(.*?)</h2>',s),sub,eng(kind,p,rcic,two),'Your trainers'))
    m=dict(id='',foot='')
    if p in('celpip','pte-coaching','pte-core-coaching'):
        s=one(r'(<section (?:class="fees" )?aria-labelledby="fees">.*?</section>)',t); d=spans(s); P=sorted(d.items(),key=lambda x:-int(re.sub(r'\D','',x[0])))
        foot='<span class="gst"><span data-inr-only>Prices include GST.</span></span>' if 'Prices include GST.' in s else ''
        m.update(hid='fees',h2=one(r'<h2 id="fees">(.*?)</h2>',s),sub=one(r'</h2>\s*<p>(.*?)</p>',s),foot=foot)
        pill='Most popular' if 'Most popular' in s else 'Full course'
        t=sub1(t,s,plans(p,t,s,kind,[x[1] for x in P],pill,m))
    elif p!='pte':
        s=one(r'(<section class="co" aria-labelledby="(?:courses|included)">.*?</section>)',t); hid=one(r'<h2 id="([^"]+)"',s)
        if p in LOC:
            P=LOC[p]; now=re.findall(r'<div class="cb-n"><b>((?:AED|NZD) \d+|(?:AED|NZD)&nbsp;\d+)</b>',s)
            if now: assert [x.replace('&nbsp;',' ') for x in now]==list(P),now
        else: P=[x[1] for x in sorted(spans(s).items(),key=lambda x:-int(re.sub(r'\D','',x[0])))]
        m.update(hid=hid,h2=one(r'<h2 id="[^"]+">(.*?)</h2>',s),sub='Every live class is just you and your trainer, at a time you choose. Your first class is free.',foot=one(r'<p class="cb-q"[^>]*>(.*?)</p>',s))
        t=sub1(t,s,plans(p,t,s,kind,P,'Full course',m))
    if p=='celpip-preparation-course':
        x='10 one-to-one sessions are CAD 195 and 22 one-to-one sessions are CAD 400'; assert t.count(x)==2 and all(re.search(rf'data-cad="CAD\s{v}"',t) for v in (210,450))
        t=t.replace(x,'10 one-to-one sessions are CAD 210 and 22 one-to-one sessions are CAD 450')
    if p in('pte-coaching-australia','pte-coaching-uk'): t=cost(p,t)
    done(p,t); n+=1
for p in () if '--french' not in sys.argv else 'delf-coaching french-online-coaching french-tutor-tef-tcf-canada online-french-classes tcf-canada-coaching tcf-canada tef-canada-coaching tef-canada'.split():
    t=rd(p); s=one(TR,t); C=[]
    for a in re.findall(r'<article.*?</article>',s,re.S):
        k=one(r'<h3>(.*?)</h3>',a).lower(); role,st,te=FR[k]
        for x in ('6 years of teaching French','A1 to C1') if k=='samuel' else ('7 years of teaching French','C1'): assert x in a,(p,x)
        C.append(card(k,role,st,te,one(r'<p class="td-t">(.*?)</p>',a),re.findall(r'<li>(.*?)</li>',a),one(r'<b>Best for you if</b> (.*?)</p>',a),p))
    t=sub1(t,s,tsec('ftr-h',one(r'<h2 id="ftr-h">(.*?)</h2>',s),one(r'<p class="td-in">(.*?)</p>',s),C,'Your trainer' if len(C)==1 else 'Your trainers'))
    f=re.findall(r'(<section class="co" id="fees".*?</section>)',t,re.S)
    if f:
        t=sub1(t,f[0],french(t,f[0])); t=re.sub(r'href="#fee-(full|two|level)"','href="#fees"',t)
        t=t.replace('<dt>Samuel or Ritika as your tutor</dt><dd>Samuel is a native French speaker with 6 years of experience. Ritika has C1-level French and 7 years of experience.</dd>','<dt>Experienced trainers</dt><dd>Your tutor has 6 to 7 years of experience teaching French and preparing students for TEF and TCF Canada.</dd>')
    done(p,t); n+=1
print(f'changed {n} pages')
