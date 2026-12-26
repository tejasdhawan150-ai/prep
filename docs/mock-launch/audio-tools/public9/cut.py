import json,subprocess,re,os,sys
from concurrent.futures import ThreadPoolExecutor as TP
D=os.path.dirname(os.path.abspath(__file__)); S=D+'/seg'; os.makedirs(S,exist_ok=True)
A='/home/user/prep/assets/'; OUT={'pte':A+'mock-pte/audio/','celpip':A+'mock-celpip/audio/','fr':A+'mock-fr/audio/'}
items=json.load(open(D+'/items.json')); ch=json.load(open(D+'/chunks.json')); V={x['id']:x for x in items}
run=lambda *a: subprocess.run(a,check=True,capture_output=True,text=True)
dur=lambda f: float(run('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f).stdout)
def sd(f,d,n='-40dB'):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','silencedetect=noise=%s:d=%s'%(n,d),'-f','null','-'],capture_output=True,text=True).stderr
    return [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',o)],[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
def lufs(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','apad=pad_dur=0.5,ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
def chunk(kv):
    c,ids=kv; f=D+'/'+c+'.mp3'; w=D+'/'+c+'.wav'; run('ffmpeg','-y','-loglevel','error','-i',f,'-ac','1','-ar','32000',w); T=dur(w); st,en=sd(w,1.55)
    p=[(a,b) for a,b in zip(st,en) if a>.3 and b<T-.3]
    if len(p)!=len(ids)-1: return c,'MISMATCH %d %d'%(len(p),len(ids)-1),[]
    cut=[0]+[(a+b)/2 for a,b in p]+[T]; return c,'ok',[(w,ids[i],cut[i],cut[i+1]) for i in range(len(ids))]
with TP(4) as ex: R=list(ex.map(chunk,ch.items()))
print({c:m for c,m,_ in R}); jobs=[j for r in R for j in r[2]]
if any(m!='ok' for _,m,_ in R): sys.exit(1)
def one(j):
    w,i,a,b=j; raw=S+'/raw_'+i+'.wav'; o=S+'/'+i+'.wav'; run('ffmpeg','-y','-loglevel','error','-ss',str(a),'-to',str(b),'-i',w,raw); d=dur(raw); s,e=sd(raw,.15,'-45dB')
    x=e[0] if s and s[0]<.05 and e else 0; y=s[-1] if s and (len(e)<len(s) or e[-1]>d-.05) else d
    t=S+'/t_'+i+'.wav'; run('ffmpeg','-y','-loglevel','error','-ss',str(max(0,x-.06)),'-to',str(min(d,y+.18)),'-i',raw,t); g=-20-lufs(t); g=max(-14,min(14,g))
    run('ffmpeg','-y','-loglevel','error','-i',t,'-af','volume=%.2fdB,alimiter=limit=0.9:level=0,afade=t=in:d=0.02,areverse,afade=t=in:d=0.05,areverse'%g,o); return i,(dur(o),g,lufs(o))
with TP(4) as ex: L=dict(ex.map(one,jobs))
json.dump(L,open(D+'/lines.json','w'))
def sil(sec): p=S+'/_g%d.wav'%(sec*100); run('ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anullsrc=r=32000:cl=mono','-t',str(sec),p); return p
gd,gs,gn=sil(.35),sil(.6),sil(.9)
outs={}
for x in items: outs.setdefault((x['x'],x['out']),[]).append(x['id'])
def join(kv):
    (x,out),ids=kv; fs=[]
    for n,i in enumerate(ids):
        if n: fs.append(gd if V[i]['v']!=V[ids[n-1]]['v'] else gs)
        fs.append(S+'/'+i+'.wav')
    l=S+'/l_%s_%s.txt'%(x,out.replace('/','_')); open(l,'w').write(''.join("file '%s'\n"%f for f in fs)); o=OUT[x]+out+'.mp3'; os.makedirs(os.path.dirname(o),exist_ok=True)
    run('ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',l,'-ac','1','-ar','32000','-b:a','64k','-map_metadata','-1',o)
    return '%s %s'%(x,out),round(dur(o),1),sum(len(V[i]['t'].split()) for i in ids)
with TP(4) as ex: J=list(ex.map(join,outs.items()))
odd=[(i,V[i]['x'],round(len(V[i]['t'].split())/d[0]*60)) for i,d in L.items() if len(V[i]['t'].split())>6 and not 95<=len(V[i]['t'].split())/d[0]*60<=235]
print('odd speed',odd); ls=[d[2] for d in L.values()]; print('loudness',min(ls),max(ls)); print('gain by voice',{c:round(sum(L[i][1] for i in ids)/len(ids),1) for c,ids in ch.items()})
for n,d,w in J: print(n,d,'s',w,'w',round(w/d*60),'wpm')
