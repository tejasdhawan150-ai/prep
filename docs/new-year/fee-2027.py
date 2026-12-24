"""1 January 2027: drop the "₹19,000 if booked by 31 December 2026" wording and show the current IELTS fee only.
Usage: python3 fee-2027.py <site folder>   (run on a clean copy of main; prints every changed page, fails loudly if a line is missed)"""
import re,glob,sys,os
W=sys.argv[1].rstrip('/'); N=r'₹(?:20,900|21,150|13,900)'; F=r' from 1 January(?: 2027)?'; OLD=r'₹(?:19,000|19,250|12,650)'; BY=r'(?:if (?:booked|you book)|for a test booked) by 31 December 2026'
R=[
 # both fees in one line: keep only the current one
 (r'('+N+r')'+F+r' \(₹21,150 for IELTS for UKVI\), or ₹19,000 and ₹19,250 '+BY,r'\1 (₹21,150 for IELTS for UKVI)'),
 (r'₹20,900; ₹21,150 for IELTS for UKVI \(₹19,000 and ₹19,250 '+BY+r'\)','₹20,900; ₹21,150 for IELTS for UKVI'),
 (r'('+N+r'(?: (?:in|at) [A-Z][A-Za-z ]{0,30}?(?:centre)?| at the Avinashi Road centre)?)'+F+r'(?:; |, or |, )'+OLD+' '+BY,r'\1'),
 (r'('+N+r'(?: in India)?)'+F+r' \('+OLD+' '+BY+r'\)',r'\1'),
 (r'₹19,000( per test| in India)? '+BY+r'(?:; |, and )₹20,900'+F,r'₹20,900\1'),
 (r'From 1 January 2027, IELTS for UKVI costs ₹21,150 \(₹19,250 '+BY+r'\)\. One Skill Retake costs ₹13,900 \(₹12,650 before that\)','IELTS for UKVI costs ₹21,150. One Skill Retake costs ₹13,900'),
 # whole sentences about the old deadline
 (r' If you book by 31 December 2026, you pay ₹19,000(?:, or ₹19,250 for UKVI)?\.',''),
 (r' (?:A test|Tests) booked by 31 December 2026 costs? ₹19,000(?:,? (?:or|and) ₹19,250(?: for UKVI)?|, even if the test date is in 2027)?\.',''),
 (r'; a test booked by 31 December 2026 costs ₹19,000\.','.'),
 # the start date is no longer needed next to the current fee
 (r'₹13,900 from 1 January 2027 \(₹12,650 before that\)','₹13,900'),
 (r'('+N+r'(?: for IELTS Academic or General Training)?) from 1 January(?: 2027)?(?=[.,;)<]| ?\(| and )',r'\1'),
 (r'(₹21,150 for IELTS on computer for UKVI) from 1 January 2027\.',r'\1.'),
 (r'<(dt|th scope="row")>Fee from 1 January 2027</',r'<\1>Fee</'),
 (r'IDP lists these fees from 1 January 2027\. They are','These are the fees IDP lists for 2027. They are'),
 (r'IELTS exam costs at IDP India fees from 1 January 2027','IELTS exam costs at IDP India’s 2027 fees'),
 # study permit page: the 2026 letters stop being valid on the same day
 (r'A letter issued for 2026 is valid only until 31 December 2026, so you need','A letter issued for 2026 was valid only until 31 December 2026, so you need'),
]
H=[ # the main fee page
 ('IELTS Exam Fee in India 2027: ₹20,900 (₹19,000 in 2026)','IELTS Exam Fee in India 2027: ₹20,900, UKVI ₹21,150',3),
 ('IELTS exam fee in India for 2027: ₹20,900 from 1 January, or ₹19,000 if booked by 31 December 2026. UKVI, retake and refund fees, and how to book.','IELTS exam fee in India for 2027: ₹20,900 including GST, and ₹21,150 for UKVI. See retake, transfer and refund charges, and how to book with IDP.',None),
 ('IELTS Exam Fee in India 2027: ₹20,900 From 1 January (₹19,000 Until 31 December 2026)','IELTS Exam Fee in India 2027: ₹20,900 for Academic and General Training',None),
 ('New IELTS fee from 1 January 2027','New IELTS fee for 2027',1),
 ('IDP lists <b>₹20,900</b> (UKVI <b>₹21,150</b>) from 1 January 2027, up from ₹19,000. IDP says a test booked by <b>31 December 2026</b> keeps the ₹19,000 fee, even if the test date is in 2027.','IDP now charges <b>₹20,900</b> (UKVI <b>₹21,150</b>), up from ₹19,000. Every new booking pays the new fee.',1),
 ('I%20want%20to%20book%20IELTS%20before%2031%20December.%20Can%20you','I%20want%20to%20book%20IELTS.%20Can%20you',1),
 ('It applies from 1 January 2027; a test booked by 31 December 2026 keeps the old ₹19,000 fee. ','The old fee was ₹19,000. ',1),
 ('<dd>₹20,900 for Academic or General Training from 1 January; ₹19,000 if booked by 31 December 2026</dd>','<dd>₹20,900 for Academic or General Training</dd>',1),
 ('<dd>₹21,150 from 1 January 2027; ₹19,250 before that</dd>','<dd>₹21,150</dd>',1),
 ('<th scope="col">Fee from 1 January 2027</th><th scope="col">Booked by 31 December 2026</th>','<th scope="col">Fee now</th><th scope="col">Old fee</th>',1),
 ('<td>₹13,900 from 1 January 2027 (₹12,650 before that)</td>','<td>₹13,900</td>',1),
 ('Is the IELTS fee increasing in 2027?','Did the IELTS fee increase in 2027?',2),
 ('Yes. IDP India lists a revised fee from 1 January 2027:','Yes. IDP India raised its fees on 1 January 2027:',2),
 ('Only if you book by 31 December 2026. IDP says such a booking keeps the ₹19,000 fee, even for a test date in 2027, which saves ₹1,900. Book only a date you can be ready for: a date change costs ₹4,750, more than the saving.','No. New bookings cost ₹20,900. IDP said that a test already booked by 31 December 2026 keeps the ₹19,000 fee, even for a test date in 2027. If you have one, change the date only if you must: a date change costs ₹4,750.',2),
 (' A test booked by 31 December 2026 costs ₹19,000, ₹19,250 or ₹18,000.','',2),
]
changed=[]
for f in sorted(glob.glob(W+'/**/index.html',recursive=True))+[W+'/llms.txt']:
    p=os.path.relpath(f,W)
    if p.startswith(('docs/','prepeve-vs-')): continue
    s=t=open(f,encoding='utf-8').read()
    if p=='how-to-book-ielts-exam/index.html':
        for a,b,n in H:
            if a in (H[0][0],H[1][0]) and 'Retake &amp; Refund Fees' in t: continue # new title and description already in place
            k=t.count(a); assert k and (n is None or k==n),(p,k,a[:70]); t=t.replace(a,b)
    for a,b in R: t=re.sub(a,b,t)
    t=t.replace(H[0][0],H[0][1])
    if t!=s:
        t=re.sub(r'(Last updated: )\d{1,2} \w+ 20\d\d',r'\g<1>1 January 2027',t); t=re.sub(r'("dateModified": ?")[\d-]+',r'\g<1>2027-01-01',t); open(f,'w',encoding='utf-8').write(t); changed.append(p)
sm=W+'/sitemap.xml'; s=open(sm,encoding='utf-8').read()
for p in changed:
    u='https://www.prepeve.com/'+p.replace('/index.html','').replace('index.html','')
    s=re.sub(r'(<loc>'+re.escape(u)+r'</loc>\s*<lastmod>)[^<]+',r'\g<1>2027-01-01',s)
open(sm,'w',encoding='utf-8').write(s)
print(len(changed),'files changed'); left=[]
for f in glob.glob(W+'/**/index.html',recursive=True)+[W+'/llms.txt']:
    p=os.path.relpath(f,W)
    if p.startswith(('docs/','prepeve-vs-')): continue
    for m in re.finditer(r'.{0,60}(?:₹19,000|₹19,250|₹12,650|31 December 2026|from 1 January 2027).{0,70}',open(f,encoding='utf-8').read()): left.append((p,m.group(0)))
print(len(left),'mentions left to look at'); [print('  ',p,'|',x) for p,x in left]
