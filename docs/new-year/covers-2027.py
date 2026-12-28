import re,glob,os,subprocess
"""2027 cover images and year labels. Usage: python3 covers-2027.py <site folder> <folder that holds the new images>"""
import sys,shutil
W=sys.argv[1].rstrip('/')+'/'; O=sys.argv[2].rstrip('/')+'/'
ks=['alberta-pnp-aaip', 'bc-pnp', 'best-ielts-books', 'canada-immigration-processing-times', 'canada-pr-card', 'canada-pr-fees', 'canada-pr-process-from-india', 'canada-pr-requirements', 'canada-study-permit-india', 'canada-visa-fees', 'canada-visitor-visa-india', 'canadian-experience-class', 'celpip-exam-fee', 'duolingo-english-test-fee-score-chart', 'express-entry-category-based-draws', 'express-entry-french-draws', 'fsw-67-points-calculator', 'how-to-prepare-for-ielts-at-home', 'ielts-coaching-fees-india', 'ielts-eligibility', 'ielts-exam-pattern', 'ielts-score-for-canada-student-visa', 'manitoba-pnp-mpnp', 'minimum-ielts-score-for-canada', 'new-brunswick-pnp', 'pgwp-canada', 'pte-exam-fee', 'pte-score-chart', 'saskatchewan-pnp-sinp', 'tcf-canada', 'toefl-score-chart']; print(len(ks),'covers')
n=0
for k in ks:
    shutil.copy(O+f'{k}-2027-prepeve.jpg',W+f'assets/img/{k}-2027-prepeve.jpg')
    hit=0
    for f in glob.glob(W+'*/index.html')+[W+'index.html',W+'sitemap.xml']:
        s=open(f,encoding='utf-8').read(); t=s.replace(f'/assets/img/{k}-prepeve.jpg',f'/assets/img/{k}-2027-prepeve.jpg')
        def alt(m): 
            a=m.group(2)
            if k=='express-entry-french-draws': a=a.replace('French draws 2026 and','French draws and')
            elif k=='express-entry-category-based-draws': a=a.replace('draws 2026:','draws 2026-2027:')
            else: a=a.replace('2026','2027')
            a=a.replace('₹18,900 and how to book your test','how to book your test')
            return m.group(1)+a+'"'
        t=re.sub(r'(<img src="/assets/img/'+re.escape(k)+r'-2027-prepeve\.jpg" alt=")([^"]*)"',alt,t)
        if t!=s: open(f,'w',encoding='utf-8').write(t); hit+=1
    if hit!=1: print('  used on',hit,'pages:',k)
def rep(p,pairs):
    f=W+p+'/index.html'; s=open(f,encoding='utf-8').read()
    for a,b,c in pairs: assert s.count(a)==c,(p,a,s.count(a)); s=s.replace(a,b)
    open(f,'w',encoding='utf-8').write(s)
rep('canada-immigration-consultant-chandigarh',[('The 2026 amounts:','The 2027 amounts:',1),('for Chandigarh applicants, 2026<','for Chandigarh applicants, 2027<',1),('Cost (2026)','Cost (2027)',1),])
C=W+'canada-immigration-consultant-chandigarh/index.html'; s=open(C,encoding='utf-8').read(); g='₹26,000 including GST in 2026.' if '₹26,000 including GST in 2026.' in s else '₹26,000 in 2026.'  # GST wording removed 28 Dec
rep('canada-immigration-consultant-chandigarh',[(g,g.replace(' in 2026',''),2)])
rep('ielts-coaching-uae',[('What is the IELTS exam fee in the UAE in 2026?','What is the IELTS exam fee in the UAE?',2)])
rep('toefl-2026-changes',[('<strong>Use 2026 practice material.</strong>','<strong>Use practice material made for the new test.</strong>',1)])
rep('ielts-cue-cards-january-april-2027',[('IELTS%20Cue%20Cards%20September%20December%202026%20page','IELTS%20Cue%20Cards%20January%20April%202027%20page',1)])
