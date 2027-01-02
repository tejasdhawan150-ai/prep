# PUBLISHED (PR 385), do not run again. Newest French draw numbers on three pages (owner: "Make 3 pages live")
import sys,re,pathlib
R=pathlib.Path(sys.argv[1])
def ed(p,reps):
    f=R/p; s=f.read_text(encoding='utf8')
    for a,b,n in reps:
        assert s.count(a)==n,(p,a[:50],s.count(a)); s=s.replace(a,b)
    f.write_text(s,encoding='utf8')
ed('book-demo-french/index.html',[
 ('Last checked for the 22 July 2026 French-language draw.','Last checked for the 16 December 2026 French-language draw.',1),
 ('<span class="v">399</span><span class="w">22 July 2026, 5,000 invitations. General draws sat in the 500s.</span>','<span class="v">424</span><span class="w">16 December 2026, 3,000 invitations. The 9 December Canadian Experience Class draw closed at 550.</span>',1),
 ('You compete only in general draws, which sat in the 500s in July 2026','You compete only in other draws. The 9 December 2026 Canadian Experience Class draw closed at 550',1),
 ('The 22 July 2026 draw cut off at 399','The 16 December 2026 draw cut off at 424',1),
 ('(as of July 2026)','(as of December 2026)',2)])
ed('canada-immigration-consultant-bangalore/index.html',[('French-language rounds in October 2026 had cut-offs of 407 and 435','French-language rounds in November and December 2026 had cut-offs of 401 and 424',1)])
ed('canada-immigration-consultant-kolkata/index.html',[('whose cut-offs in October 2026 were 407 and 435','whose cut-offs in November and December 2026 were 401 and 424',1)])
sm=R/'sitemap.xml'; s=sm.read_text(encoding='utf8')
for p in ('book-demo-french','canada-immigration-consultant-bangalore','canada-immigration-consultant-kolkata'):
    s,n=re.subn(r'(/%s</loc><lastmod>)[\d-]+'%p,r'\g<1>2026-12-31',s); assert n==1
sm.write_text(s,encoding='utf8'); print('ok 3 pages')
