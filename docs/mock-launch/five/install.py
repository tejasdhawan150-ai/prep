# copies finished tests into the repo; sets CELPIP pictures and their descriptions
import json,re,os,sys
SP='/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad/five/'; R='/home/user/prep/assets/'
sc=json.load(open(SP+'scenes.json')); D={'pte':'mock-pte','celpip':'mock-celpip','fr':'mock-fr'}
for x,d in D.items():
    for n in range(2,6):
        f=SP+f'{x}/test{n}.js'
        if not os.path.exists(f): print('missing',x,n); continue
        s=open(f).read()
        if x=='celpip':
            alt,txt=sc[str(n)]
            s=re.sub(r'\n/\* scene set by install \*/[\s\S]*$','',s).rstrip()+'\n/* scene set by install */\nwindow.PE_TEST.scene = '+json.dumps(f'<img class="pm-scene" src="/assets/mock-celpip/scenes/{n}.webp" width="1200" height="675" alt="{alt}" decoding="async">')+';\n/* What the picture shows, for the AI marker only. */\nwindow.PE_TEST.sceneText = '+json.dumps(txt)+';\n'
        open(R+d+f'/test{n}.js','w').write(s); print('ok',x,n)
