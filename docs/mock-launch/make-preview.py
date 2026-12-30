import re,subprocess,os
R='/home/user/prep/'; SP='/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad/'
os.makedirs(R+'assets/img/mock',exist_ok=True)
for n,src in {'ielts':'ex/v2-375.png','pte':'w-D-pte-s0-03.png','celpip':'w-D-celpip-s3-03.png','french':'w-D-french-s2-00.png'}.items():
    subprocess.run(['convert',SP+src,'-crop','750x1180+0+0','+repage','-quality','82',R+f'assets/img/mock/{n}-mock-test.webp'],check=True)
CSS='''<style>
.mkb{display:grid;gap:20px;align-items:center;border:1px solid var(--line);border-radius:var(--r-lg);background:#fff;padding:22px;margin:2em 0}
.mkb h2{margin:0 0 8px!important}.mkb p{margin:0 0 12px}.mkb ul{list-style:none;padding:0!important;margin:0 0 16px!important;display:grid;gap:8px}
.mkb li{position:relative;padding-left:28px;margin:0!important}.mkb li:before{content:"\\2713";position:absolute;left:0;top:0;color:#15803D;font-weight:800}
.mkb .mk-sm{font-size:.9rem;color:var(--muted);margin:12px 0 0}
.mkb figure{margin:0}.mkb img{display:block;width:100%;max-width:270px;height:auto;margin:0 auto;border:1px solid var(--line);border-radius:18px;box-shadow:0 10px 28px rgba(15,23,42,.12)}
@media(min-width:680px){.mkb{grid-template-columns:minmax(0,1fr) 250px;padding:26px 28px}}
</style>
'''
def block(k,h,p,items,btn,href,note,alt):
    return CSS+f'''<section class="mkb" aria-labelledby="mkb-h">
<div><h2 id="mkb-h">{h}</h2>
<p>{p}</p>
<ul>{''.join('<li>'+i+'</li>' for i in items)}</ul>
<a class="btn btn-primary" href="{href}" data-cta="{k}-mock-block">{btn}</a>
<p class="mk-sm">{note}</p></div>
<figure><img src="/assets/img/mock/{k}-mock-test.webp" alt="{alt}" width="750" height="1180" loading="lazy" decoding="async"></figure>
</section>
'''
B={
'pte-coaching':('pte','Can I take a free PTE mock test before I join?','Yes. PrepEve has a free online PTE Academic practice test, so you can see your weak tasks before you pay for anything.',['<strong>25 tasks</strong> in 20 PTE question types, across all four skills','An <strong>estimated score from 10 to 90</strong> for each skill','<strong>Every answer explained</strong>, with your weakest task types listed first','AI feedback on your essay and summaries'],'Take the free PTE mock test','/pte-mock-test','Shorter than the real PTE. Scores are estimates, not official Pearson scores.','PrepEve PTE mock test on a phone: a Describe Image question with a line graph and a recording timer'),
'celpip':('celpip','Can I take a free CELPIP mock test before I join?','Yes. PrepEve has a free online CELPIP-General practice test, so you can check your level before you book classes.',['<strong>62 Listening and Reading questions</strong>, 2 Writing tasks and 4 Speaking tasks','An <strong>estimated CELPIP and CLB level</strong> for each skill','<strong>Every answer explained</strong>, with transcripts for Listening','AI feedback on your email, survey response and speaking'],'Take the free CELPIP mock test','/celpip-mock-test','Shorter than the real CELPIP (4 of 8 Speaking tasks). Levels are estimates, not official scores.','PrepEve CELPIP mock test on a phone: the Describing a Scene speaking task with a market picture and a timer'),
'french-online-coaching':('french','Can I test my French level for TEF or TCF Canada for free?','Yes. PrepEve has a free online French practice test for TEF Canada and TCF Canada, with instructions in English.',['<strong>30 Listening and Reading questions</strong>, 2 Writing tasks and 2 Speaking tasks','An <strong>estimated NCLC level</strong> for each skill, so you can see how far you are from NCLC 7','<strong>Every answer explained in English</strong>','AI corrections on your French writing'],'Take the free French practice test','/french-mock-test','Shorter than the real exams, and it covers A2 to B2. Levels are estimates, not official TEF or TCF scores.','PrepEve French practice test on a phone: a writing task in French with accent keys'),
}
for f,a in B.items():
    p=R+f+'/index.html'; s=open(p).read()
    if 'mkb-h' in s: s=re.sub(r'<style>\n\.mkb[\s\S]*?</section>\n','',s)
    i=s.find('class="trs"') if 'class="trs"' in s else s.find('class="ftr"'); j=s.index('</section>',i)+len('</section>\n'); s=s[:j]+block(*a)+s[j:]; open(p,'w').write(s)
# IELTS landing: free test on top of the existing guide, same address
p=R+'ielts-mock-test/index.html'; s=subprocess.run(['git','-C',R,'show','origin/main:ielts-mock-test/index.html'],capture_output=True,text=True).stdout
T='Free IELTS Mock Test Online: AI Speaking Test & Band Score'; D='Take a free IELTS mock test online with an AI speaking examiner. All 4 sections, real timing, an estimated band score and every answer explained. Academic and General.'
old=re.search(r'<title>(.*?)</title>',s)[1]; od=re.search(r'name="description" content="(.*?)"',s)[1]
s=s.replace(f'<title>{old}</title>','<title>'+T.replace('&','&amp;')+'</title>').replace(od,D).replace('property="og:title" content="'+old,'property="og:title" content="'+T.replace('&','&amp;'))
s=s.replace('"headline": "IELTS Mock Test"','"headline": "Free IELTS Mock Test Online with an AI Speaking Examiner"')
s=s.replace('<h1>IELTS Mock Test</h1>','<h1>Free IELTS mock test online with an AI speaking examiner</h1>')
a=s.index('<p class="city-banner">'); b=s.index('<aside class="lead-box"')
top='''<p class="answer">PrepEve\u2019s free IELTS mock test is a full practice exam you take online: Listening, Reading, Writing and Speaking, with real timing. An AI examiner asks the Speaking questions on video. You get an estimated band score and an explanation for every Listening and Reading answer.</p>
'''+block('ielts','Take the free IELTS mock test','Choose Academic or General Training. Do the full test, or practise one section at a time.',['<strong>Listening:</strong> 4 parts, 40 questions, played once','<strong>Reading:</strong> 3 passages, 40 questions, 60 minutes','<strong>Writing:</strong> 2 tasks, 60 minutes, with AI feedback','<strong>Speaking:</strong> 3 parts with an AI video examiner'],'Start the free mock test','/ielts-mock-test/start','Best on a laptop, or on a phone with headphones. You need a microphone for Speaking.','PrepEve IELTS mock test on a phone: the AI examiner listening during Speaking Part 1').replace('margin:2em 0}','margin:0 0 1.4em}',1).replace('loading="lazy" ','')+'''
<h2 id="inside">What do you get in PrepEve\u2019s free IELTS mock test?</h2>
<dl class="keyfacts">
<dt>Price</dt><dd>Free</dd>
<dt>Exam type</dt><dd>Academic or General Training</dd>
<dt>Length</dt><dd>About 2 hours 45 minutes, or one section at a time</dd>
<dt>Texts and audio</dt><dd>Real exam length, written by PrepEve</dd>
<dt>Score</dt><dd>Estimated band for each section and overall</dd>
<dt>Explanations</dt><dd>All 80 Listening and Reading answers explained</dd>
<dt>Speaking</dt><dd>AI examiner on video; play back and save your recordings</dd>
</dl>
<h2 id="score">How is your IELTS band score worked out?</h2>
<p>Listening and Reading are marked against the answer key and converted to a band. Writing and Speaking are marked by AI using the public IELTS band descriptors, so treat those two as an estimate. Only the real exam gives an official score. If you want a person to check your Writing and Speaking, send them to a PrepEve trainer on WhatsApp after the test.</p>
<h2 id="examiner">How does the AI speaking examiner work?</h2>
<p>She asks each question out loud, listens while you answer, and moves on when your time is up, like a real examiner. She covers Part 1, the Part 2 cue card with one minute to prepare, and Part 3. She is computer-made and is there for practice.</p>
'''
s=s[:a]+top+s[b:]
# keep one definition style: the old keyfacts and guide stay below; update the FAQ in both places
q='Yes. Official IELTS websites publish free sample tests, and you can use our free sample paper to practise every question type.'
n='Yes. PrepEve\u2019s free IELTS mock test covers all four sections online, with an AI speaking examiner and an estimated band score. Official IELTS websites also publish free sample tests.'
print('faq places',s.count(q)); s=s.replace(q,n)
s=s.replace('<li><strong>Free official samples:</strong>','<li><strong>PrepEve\u2019s free mock test:</strong> all four sections online with an AI speaking examiner, at the top of this page.</li><li><strong>Free official samples:</strong>')
open(p,'w').write(s); print(len(T),len(D))
