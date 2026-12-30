# checks that every written word is heard in the English lines: a grammar where any word may be missing
import sys; sys.path.insert(0,sys.argv[1]+'/ps')
import json,re,subprocess
from multiprocessing import Pool
D=sys.argv[1]+'/aud3/'; I=[x for x in json.load(open(D+'items.json')) if x['x']!='fr']
def go(x):
    from pocketsphinx import Decoder,Config,get_model_path
    import os
    global DEC
    if 'DEC' not in globals():
        m=get_model_path('en-us'); DEC=Decoder(Config(hmm=m+'/en-us',dict=m+'/cmudict-en-us.dict',lm=None,loglevel='FATAL',samprate=16000,beam=1e-70,wbeam=1e-50,pbeam=1e-70,maxhmmpf=-1))
    ws=[w.strip("'") for w in re.findall(r"[a-z']+",x['t'].lower().replace('’',"'"))]; ws=[w for w in ws if w]
    oov=[w for w in ws if DEC.lookup_word(w) is None]
    k=[w for w in ws if w not in oov]; n=len(k); tr=[]
    for i,w in enumerate(k):
        tr.append((i,i+1,0.95,w))
        if i+1<n: tr.append((i,i+2,0.05,k[i+1]))
    DEC.add_fsg('g',DEC.create_fsg('g',0,n,tr))
    DEC.activate_search('g')
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',D+'seg/'+x['id']+'.wav','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    DEC.start_utt(); DEC.process_raw(raw,full_utt=True); DEC.end_utt()
    h=[re.sub(r'\(\d+\)','',s.word) for s in DEC.seg() if not re.match(r'[<\[(]',s.word)]
    miss=[]; j=0
    for w in [w for w in ws if w not in oov]:
        if j<len(h) and h[j]==w: j+=1
        else: miss.append(w)
    return x['id'],x['out'],x['v'],len(ws),oov,miss
if __name__=='__main__':
    n=int(sys.argv[2]) if len(sys.argv)>2 else len(I)
    with Pool(2) as p:
        R=p.map(go,sorted(I,key=lambda x:-len(x['t']))[:n] if n==len(I) else I[:n],chunksize=1)
    print('lines',len(R),'words',sum(r[3] for r in R),'missing',sum(len(r[5]) for r in R)); 
    for r in sorted(R):
        if r[5]: print(r[0],r[1],r[2],'missing:',' '.join(r[5]))
    print('not in dictionary:',sorted({w for r in R for w in r[4]}))
