const N=process.argv[2],f=process.argv[3]||__dirname+'/test'+N+'.js';global.window={};require(f);const T=window.PE_TEST,E=[],W=[];
const e=x=>E.push(x),w=x=>W.push(x);
const txt=h=>String(h||'').replace(/<[^>]+>/g,' ').replace(/&rsquo;|\u2019/g,"'").replace(/&ndash;|&mdash;/g,'-').replace(/&pound;/g,'£').replace(/&amp;/g,'&').replace(/&nbsp;/g,' ').replace(/\s+/g,' ').trim();
const wc=t=>(txt(t).match(/\S+/g)||[]).length,nm=t=>txt(t).toLowerCase().replace(/[^a-z0-9'.£ -]/g,' ').replace(/[-]/g,' ').replace(/\s+/g,' ');
if(T.id!=N)e('id');if(!T.full)e('full:true missing');
const limit=s=>{s=txt(s).toUpperCase();if(/ONE WORD ONLY/.test(s))return[1,0];if(/ONE WORD AND\/OR A NUMBER/.test(s))return[1,1];if(/NO MORE THAN TWO WORDS AND\/OR/.test(s))return[2,1];if(/NO MORE THAN TWO WORDS/.test(s))return[2,0];if(/NO MORE THAN THREE WORDS AND\/OR/.test(s))return[3,1];if(/NO MORE THAN THREE WORDS/.test(s))return[3,0];return null;};
const types={L:new Set(),A:new Set(),G:new Set()};
function groups(gs,from,to,ans,exp,src,tag,name){let exp_n=from;const seen=new Set();
 gs.forEach(g=>{types[tag].add(g.type+(g.yn?'-yn':''));if(g.from!==exp_n)e(name+': group starts '+g.from+', expected '+exp_n);exp_n=g.to+1;
  const ns=[];
  if(g.type==='gap'){const m=[...g.html.matchAll(/\[\[(\d+)\]\]/g)].map(x=>+x[1]);ns.push(...m);const L=limit(g.instructions);if(!L)e(name+' Q'+g.from+': word limit not recognised in instructions');
   m.forEach(n=>{const a=ans[n];if(!Array.isArray(a)){e(name+' Q'+n+': gap answer must be array');return;}
    const a0=nm(a[0]);if(L){const words=a0.trim().split(' ').filter(x=>!/^[£$]?\d[\d.,:]*(st|nd|rd|th|am|pm)?$/.test(x));if(words.length>L[0]&&!/^[a-z]{0,2}\d/.test(a0))e(name+' Q'+n+': "'+a[0]+'" breaks the word limit');}
    if(!nm(src).includes(a0.trim())&&!a.some(x=>nm(src).includes(nm(x).trim())))(/\d/.test(a0)||tag==='L'?w:e)(name+' Q'+n+': "'+a[0]+'" not found word for word in the text');});}
  else if(g.type==='multi'){if(g.to-g.from!==1)e(name+' multi must cover 2 numbers');ns.push(g.from,g.to);if(!g.q||!g.o||g.o.length<5)e(name+' Q'+g.from+': multi needs q and 5 options');if(ans[g.from]===ans[g.to])e(name+' multi same answers');[g.from,g.to].forEach(n=>{if(!/^[A-E]$/.test(ans[n]))e(name+' Q'+n+' bad letter');});}
  else{(g.items||[]).forEach(i=>ns.push(i.n));const c={};
   g.items.forEach(i=>{const a=ans[i.n];c[a]=(c[a]||0)+1;
    if(g.type==='mcq'){if(!i.o||i.o.length<3)e(name+' Q'+i.n+': options');if(!/^[A-D]$/.test(a)||a.charCodeAt(0)-65>=i.o.length)e(name+' Q'+i.n+': bad letter '+a);}
    else if(g.type==='tfng'){if(!(g.yn?['YES','NO','NOT GIVEN']:['TRUE','FALSE','NOT GIVEN']).includes(a))e(name+' Q'+i.n+': bad '+a);}
    else if(g.type==='headings'){const l=g.list.map(x=>x.split(/\s+/)[0]);if(!l.includes(a))e(name+' Q'+i.n+': heading '+a+' not in list');}
    else if(g.type==='match'){if(!g.letters.includes(a)||a.length!==1)e(name+' Q'+i.n+': letter '+a);}});
   if(g.type==='mcq'&&g.items.length>=4&&Math.max(...Object.values(c))>Math.ceil(g.items.length/2))w(name+' Q'+g.from+'-'+g.to+': one letter used too often '+JSON.stringify(c));
   if(g.type==='tfng'&&Object.keys(c).length<3)e(name+' Q'+g.from+': T/F/NG set lacks one answer type');
   if(g.type==='headings'){if(g.list.length<g.items.length+2)e(name+': needs 2 spare headings');if(Math.max(...Object.values(c))>1)e(name+': heading used twice');}}
  ns.forEach(n=>{if(seen.has(n))e(name+' Q'+n+' twice');seen.add(n);if(ans[n]==null)e(name+' Q'+n+': no answer');if(!exp||!exp[n]||wc(exp[n])<6)e(name+' Q'+n+': explanation missing or too short');});
  for(let n=g.from;n<=g.to;n++)if(!ns.includes(n))e(name+' Q'+n+' missing from group');});
 if(exp_n!==to+1)e(name+': ends at '+(exp_n-1)+', expected '+to);}
const LR=[[600,800],[600,800],[700,900],[700,900]];let lt=0;const cnt=[];
T.listening.parts.forEach((p,i)=>{const s=p.script.map(x=>x[1]).join(' '),n=wc(s);lt+=n;cnt.push(n);if(n<LR[i][0])e('Listening Part '+(i+1)+': '+n+' words, need '+LR[i][0]);if(n>LR[i][1]+100)w('Listening Part '+(i+1)+': '+n+' words');
 groups(p.groups,1+i*10,10+i*10,p.answers,p.explain,s,'L','L'+(i+1));if(p.script.some(x=>!/^[MF]$/.test(x[0])))e('L'+(i+1)+': gender');
 if(i<3){if(!(p.split>0&&p.split<p.script.length))e('L'+(i+1)+': split missing');if(!p.intro2)e('L'+(i+1)+': intro2 missing');const m=(p.intro||'').match(/questions? (\d+) (?:to|and) (\d+)/i),m2=(p.intro2||'').match(/questions? (\d+) (?:to|and) (\d+)/i);if(!m||!m2||+m[1]!==1+i*10||+m2[2]!==10+i*10||+m2[1]!==+m[2]+1)e('L'+(i+1)+': question ranges in intro/intro2 wrong');
  else{const h1=nm(p.script.slice(0,p.split).map(x=>x[1]).join(' ')),h2=nm(p.script.slice(p.split).map(x=>x[1]).join(' '));for(const k in p.answers){const a=p.answers[k];if(!Array.isArray(a))continue;const h=+k<=+m[2]?h1:h2;if(!a.some(x=>h.includes(nm(x).trim())))w('L'+(i+1)+' Q'+k+': "'+a[0]+'" not found in its half');}}}
 if(new Set(p.script.map(x=>x[0])).size!==((i===0||i===2)?2:1))e('L'+(i+1)+': wrong number of voices');
 if(/[()[\]]/.test(s))w('L'+(i+1)+': brackets in script');});
if(lt<2600)e('Listening total '+lt);
[['readingA','A',2300,2750],['readingG','G',2150,2700]].forEach(([k,t,lo,hi])=>{const R=T[k];let tot=0;const c=[];const rng=[[1,13],[14,26],[27,40]];if(R.passages.length!==3)e(k+' passages');
 R.passages.forEach((p,i)=>{const n=wc(p.text);tot+=n;c.push(n);if(t==='A'&&(n<750||n>980))e(k+' passage '+(i+1)+': '+n+' words');const a=p.groups[0].from,b=p.groups[p.groups.length-1].to;if(t==='A'&&(a!==rng[i][0]||b!==rng[i][1]))e(k+' passage '+(i+1)+' covers '+a+'-'+b);groups(p.groups,i?R.passages[i-1].groups.slice(-1)[0].to+1:1,b,R.answers,R.explain,p.text+' '+p.heading,t,k+(i+1));});
 if(R.passages[2].groups.slice(-1)[0].to!==40)e(k+' must end at 40');if(tot<lo||tot>hi+50)e(k+' total '+tot+' words, need '+lo+'-'+hi);if(t==='G'&&c[2]<750)e('GT section 3: '+c[2]);console.log(k,c.join('+'),'=',tot);});
if(types.A.size<5)e('Academic types: '+[...types.A]);if(types.G.size<4)e('GT types');if(types.L.size<4)e('Listening types: '+[...types.L]);
const c=T.writing.academic.t1.chart;if(!c||!['bar','line','pie','table','process'].includes(c.type))e('chart type');
if(c&&(c.type==='bar'||c.type==='line'))c.series.forEach(s=>{if(s[1].length!==c.x.length)e('chart series length '+s[0]);if(Math.max(...s[1])>c.max)e('chart max');});
if(c&&c.type==='pie')c.pies.forEach(p=>{if(Math.abs(p.slices.reduce((a,b)=>a+b[1],0)-100)>0.01)e('pie total '+p.title);});
['academic','gt'].forEach(m=>['t1','t2'].forEach(t=>{if(!T.writing[m][t].prompt)e('prompt '+m+t);}));
const S=T.speaking;if(S.part1.length!==9)e('part1 needs 9');if(S.part3.length!==5)e('part3 needs 5');if(!S.part2.follow||S.part2.points.length!==3)e('part2');if(!S.topic)e('topic');
console.log('listening',cnt.join('+'),'=',lt);for(const k in types)console.log('types',k,[...types[k]].join(', '));
W.forEach(x=>console.log('warn:',x));E.forEach(x=>console.log('ERROR:',x));console.log(E.length?'FAIL '+E.length:'PASS');process.exit(E.length?1:0);
