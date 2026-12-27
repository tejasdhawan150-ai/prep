import re,subprocess,collections,json,sys
R=sys.argv[1]
g=lambda p,s:re.findall(p,s,re.S)
def sents(s):
    m=g(r'<main.*?</main>',s)[0]; m=re.sub(r'<(script|style|svg)\b.*?</\1>','',m,flags=re.S); m=re.sub(r'</(p|li|td|th|dt|dd|h\d|summary|div)>','\n',m); t=re.sub(r'<[^>]+>','',m)
    return [re.sub(r'\s+',' ',x).strip(' .') for x in t.split('\n') if len(x.strip())>14]
for p in ['tef-canada-coaching','tcf-canada-coaching','french-online-coaching','online-french-classes','french-tutor-tef-tcf-canada','tef-canada','tcf-canada']:
    b=open(f'{R}/{p}/index.html',encoding='utf-8').read(); a=subprocess.run(['git','-C',R,'show','origin/main:'+p+'/index.html'],capture_output=True).stdout.decode()
    bad=[n for n,q in [('title',r'<title>.*?</title>'),('h1',r'<h1.*?</h1>'),('desc',r'<meta name="description"[^>]*>'),('fields',r'<(?:input|select|option|button type)[^>]*>'),('faq',r'<details><summary>.*?</details>')] if g(q,a)!=g(q,b)]
    sch=lambda s:re.sub(r'"dateModified": ?"[^"]*"','',''.join(g(r'<script type="application/ld\+json">.*?</script>',s)))
    if sch(a)!=sch(b): bad.append('schema')
    [json.loads(x) for x in g(r'<script type="application/ld\+json">(.*?)</script>',b)]
    mb=g(r'<main.*?</main>',b)[0]; B=' '.join(sents(b)); ids=[k for k,v in collections.Counter(g(r'\sid="([^"]+)"',b)).items() if v>1]
    im=[k for k,v in collections.Counter(g(r'<img[^>]*src="([^"]+)"',mb)).items() if v>1]; dead=[h for h in set(g(r'href="#([a-z0-9-]+)"',b)) if f'id="{h}"' not in b]
    rup=len(re.findall('₹',re.sub(r'<span class="px"[^>]*>.*?</span>','',mb))); rupa=len(re.findall('₹',re.sub(r'<span class="px"[^>]*>.*?</span>','',g(r'<main.*?</main>',a)[0])))
    print('\n##',p,'changed:',bad,'dup ids',ids,'repeat photos',im,'dead links',dead,'| rupee outside switch now/before',rup,rupa)
    for x in dict.fromkeys(sents(a)):
        if x not in B: print('   -',x[:150])
