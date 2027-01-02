"""Footer: take out the "Canada PR" column (heading and its 4 links) on every page. Owner's request.
Run: python3 -I footer-no-canada-pr.py <site root>. The pages themselves and all other links stay."""
import glob,hashlib,os,re,sys
R=sys.argv[1].rstrip('/')
COL=re.compile(r'\n?[ \t]*<div>\s*<h2 class="foot-h">Canada PR</h2><ul>(?:<li><a href="/(?:canada-pr-application-help|canada-pr-requirements|canada-pr-language-requirements|crs-calculator)">[^<]*</a></li>){4}</ul></div>')
c=R+'/assets/css/prepeve.css'; s=open(c,encoding='utf8').read(); old=s
a='.foot-top{grid-template-columns:1.7fr repeat(4,minmax(0,1fr));gap:28px}'
if a in s:
    assert s.count(a)==1
    s=s.replace(a,'.foot-top{grid-template-columns:1.7fr repeat(3,minmax(0,1fr));gap:28px}')
    b='@media(max-width:899px){.foot .foot-top li a{min-height:40px;line-height:40px}}'; assert s.count(b)==1
    # three columns left: on a phone the last one takes the full width with its links in two columns, so no gap
    s=s.replace(b,b[:-1]+'.foot-top>div:last-child{grid-column:1/-1}.foot-top>div:last-child ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:20px}}')
    open(c,'w',encoding='utf8').write(s)
n=v=0; H=hashlib.md5(s.encode()+open(R+'/assets/js/prepeve.js','rb').read()).hexdigest()[:8]  # same rule as scripts/bump-assets.sh
for f in sorted(glob.glob(R+'/**/*.html',recursive=True)):
    t=open(f,encoding='utf8').read(); u,k=COL.subn('',t); assert k<2,f
    if s!=old: u=re.sub(r'(prepeve\.(?:css|js)\?v=)[0-9a-f]{8}',r'\g<1>'+H,u)
    if 'foot-h">Canada PR<' in u: sys.exit('column left in '+f)
    if u!=t: open(f,'w',encoding='utf8').write(u); n+=k; v+=1
print(f'column removed on {n} pages, {v} files updated' if v else 'no change')
