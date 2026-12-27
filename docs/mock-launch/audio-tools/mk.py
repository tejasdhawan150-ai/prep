# python3 mk.py N OUTDIR : cut chunks into lines, build p1a/p1b.. narration and examiner clips
import json,subprocess,re,os,sys
from concurrent.futures import ThreadPoolExecutor as TP
N,OUT=sys.argv[1:3]; D=os.path.dirname(os.path.abspath(__file__))+'/f'+N; S=D+'/seg'; os.makedirs(S,exist_ok=True); os.makedirs(OUT,exist_ok=True)
items=json.load(open(D+'/items.json')); ch=json.load(open(D+'/chunks.json')); V={x['id']:x for x in items}
run=lambda *a: subprocess.run(a,check=True,capture_output=True,text=True)
dur=lambda f: float(run('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f).stdout)
def sd(f,d,n='-40dB'):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','silencedetect=noise=%s:d=%s'%(n,d),'-f','null','-'],capture_output=True,text=True).stderr
    return [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',o)],[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
jobs=[]
for c,ids in ch.items():
    f=D+'/'+c+'.mp3'; w=D+'/'+c+'.wav'; run('ffmpeg','-y','-loglevel','error','-i',f,'-ac','1','-ar','32000',w); T=dur(w); st,en=sd(w,1.8)
    p=[(a,b) for a,b in zip(st,en) if a>.3 and b<T-.3]
    if len(p)!=len(ids)-1: print('MISMATCH',c,len(p),len(ids)-1); sys.exit(1)
    cut=[0]+[(a+b)/2 for a,b in p]+[T]; jobs+=[(w,ids[i],cut[i],cut[i+1]) for i in range(len(ids))]
def one(j):
    w,i,a,b=j; raw=S+'/raw_'+i+'.wav'; o=S+'/'+i+'.wav'; run('ffmpeg','-y','-loglevel','error','-ss',str(a),'-to',str(b),'-i',w,raw); d=dur(raw); s,e=sd(raw,.15)
    x=e[0] if s and s[0]<.05 and e else 0; y=s[-1] if s and (len(e)<len(s) or e[-1]>d-.05) else d
    run('ffmpeg','-y','-loglevel','error','-ss',str(max(0,x-.05)),'-to',str(min(d,y+.15)),'-i',raw,'-af',('volume=-4dB' if V[i]['v']=='M' else 'volume=3.5dB,alimiter=limit=0.9:level=0')+(',atempo=0.85' if i.startswith('L4a') else ''),o); return i,dur(o)
with TP(4) as ex: L=dict(ex.map(one,jobs))
def sil(sec,n): p=S+'/'+n+'.wav'; run('ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anullsrc=r=32000:cl=mono','-t',str(sec),p); return p
g2,g1=sil(.5,'_g2'),sil(.85,'_g1')
for k in range(1,5):
    for h in 'ab':
        ids=[x['id'] for x in items if x['id'].startswith('L%d%s_'%(k,h))]
        if not ids: continue
        fs=[]
        for n,i in enumerate(ids):
            if n: fs.append(g2 if V[i]['v']!=V[ids[n-1]]['v'] else g1)
            fs.append(S+'/'+i+'.wav')
        l=S+'/l%d%s.txt'%(k,h); open(l,'w').write(''.join("file '%s'\n"%x for x in fs)); run('ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',l,'-ac','1','-b:a','64k',OUT+'/p%d%s.mp3'%(k,h))
for i in V:
    if not i.startswith('L'): run('ffmpeg','-y','-loglevel','error','-i',S+'/'+i+'.wav','-ac','1','-b:a','64k',OUT+'/'+i+'.mp3')
rate=[(i,len(V[i]['t'].split())/d*60) for i,d in L.items() if len(V[i]['t'].split())>6]
print('odd speed (words/min):',[(i,round(r)) for i,r in rate if r<95 or r>245])
print({f[:-4]:round(dur(OUT+'/'+f),1) for f in sorted(os.listdir(OUT)) if f.endswith('.mp3')})
