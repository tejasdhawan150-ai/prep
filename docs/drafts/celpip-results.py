"""PUBLISHED 2 January 2027 (PR 395), do not run again. One CELPIP results section (four results together) on /celpip-preparation-course and /celpip, opened by the Results tab.
Pictures show results only; registration numbers are removed from the pictures, not just covered.
Run: python3 -I celpip-results.py <site root>. Running it twice changes nothing."""
import sys, os, re, shutil
R=sys.argv[1].rstrip('/'); S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'celpip-results'); I=R+'/assets/img/results'
RES=((12,11,12,10),(10,11,10,11),(9,9,9,10),(9,8,7,7))
CSS='''<style id="cel-res">.cres{scroll-margin-top:96px}
.cres-g{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;margin:18px -20px 0;padding:2px 20px 12px;scroll-padding-left:20px}
.cres-g figure{flex:0 0 84%;margin:0;scroll-snap-align:start}
.cres-g img{display:block;width:100%;height:auto;border:1px solid var(--line-2,#D5DBE8);border-radius:16px}
@media(min-width:760px){.cres-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;overflow:visible;margin:22px 0 0;padding:0}}</style>
'''
def fig(r):
    n='celpip-'+'-'.join(map(str,r)); what='score report' if r==(9,8,7,7) else 'score message'
    return (f'<figure><picture><source srcset="/assets/img/results/{n}.webp" type="image/webp"><img src="/assets/img/results/{n}.jpg" '
            f'alt="CELPIP {what} of a PrepEve student: Listening {r[0]}, Reading {r[1]}, Writing {r[2]}, Speaking {r[3]}. Personal details hidden." width="960" height="620" loading="lazy"></picture></figure>')
def sec(extra): return f'''<section class="cres" id="results" aria-labelledby="results-h">
<h2 id="results-h">CELPIP results of our students</h2>
<p>These CELPIP results were shared by PrepEve students. Three reached CLB 9 or higher in all four skills, and one reached CLB 7 or higher. Every student starts from a different place, so we never promise a level.{extra}</p>
<div class="cres-g" tabindex="0" role="group" aria-label="CELPIP results">
{chr(10).join(fig(r) for r in RES)}
</div>
</section>

'''
def tab(h):
    assert h.count('<a href="/#results">Results</a>')==2
    return h.replace('<a href="/#results">Results</a>','<a href="#results">Results</a>')
def put(f,h):
    assert h.count('</head>')==1 and h.count('id="results"')==1
    open(f,'w',encoding='utf8').write(h.replace('</head>',CSS+'</head>'))
ca=R+'/celpip-preparation-course/index.html'; c=open(ca,encoding='utf8').read()
if 'id="cel-res"' in c: print('no change'); sys.exit()
for r in RES:
    for x in ('jpg','webp'): n='celpip-'+'-'.join(map(str,r))+'.'+x; shutil.copyfile(f'{S}/{n}',f'{I}/{n}')
# Canada page: the two separate results become one section
a=c.index('<section class="cel-r cel-s" aria-labelledby="proof-sms">'); b=c.index('<section class="cel-r" aria-labelledby="proof">'); e=c.index('</section>',b)+len('</section>')
assert a<b and '<section class="bw" aria-labelledby="parts">' in c[e:e+60]
c=c[:a]+sec(' PrepEve is rated <a href="/#google-reviews">4.7 on Google from 300+ reviews</a>.').rstrip()+c[e:]
c,n=re.subn(r'<style id="cel-s-css">.*?</style>\n','',c,flags=re.S); assert n==1
put(ca,tab(c))
for x in ('jpg','webp'): os.remove(f'{I}/celpip-10-11.{x}')   # replaced by celpip-10-11-10-11
# India and everyone else: after the trainers
m=R+'/celpip/index.html'; h=open(m,encoding='utf8').read(); k='<section class="mkb" aria-labelledby="mkb-h">'; assert h.count(k)==1
put(m,tab(h.replace(k,sec('')+k)))
print('added to 2 pages')
