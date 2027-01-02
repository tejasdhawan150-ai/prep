"""PUBLISHED 2 January 2027 (PR 394), do not run again. CELPIP score message (10, 11, 10, 11) on /celpip-preparation-course, registration number removed from the picture.
Run: python3 -I celpip-message-result.py <site root>. Running it twice changes nothing."""
import sys, os, shutil
R=sys.argv[1].rstrip('/'); S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'celpip-message')
f=R+'/celpip-preparation-course/index.html'; h=open(f,encoding='utf8').read()
if 'id="proof-sms"' in h: print('no change'); sys.exit()
W,H=798,1490
for x in ('jpg','webp'): shutil.copyfile(f'{S}/celpip-10-11.{x}', f'{R}/assets/img/results/celpip-10-11.{x}')
t=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in (('Listening',10),('Reading',11),('Writing',10),('Speaking',11)))
SEC=f'''<section class="cel-r cel-s" aria-labelledby="proof-sms">
<div><h2 id="proof-sms">CELPIP 10 or higher in every part</h2>
<p>This PrepEve student scored 10 in Listening and Writing, and 11 in Reading and Speaking. That is CLB 10 or higher in all four skills.</p>
<dl class="cel-l">{t}</dl></div>
<figure><picture><source srcset="/assets/img/results/celpip-10-11.webp" type="image/webp"><img src="/assets/img/results/celpip-10-11.jpg" alt="CELPIP score message of a PrepEve student: Listening 10, Reading 11, Writing 10, Speaking 11. Registration number hidden." width="{W}" height="{H}" loading="lazy"></picture></figure>
</section>

'''
a='<section class="cel-r" aria-labelledby="proof">'; assert h.count(a)==1 and h.count('</head>')==1
CSS='<style id="cel-s-css">.cel-s img{max-width:300px;border-radius:20px}</style>\n'
open(f,'w',encoding='utf8').write(h.replace(a,SEC+a).replace('</head>',CSS+'</head>')); print('added')
