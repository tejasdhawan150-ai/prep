// node plan.js N -> f{N}/items.json (ordered clips) and f{N}/{M,F}{k}.txt chunks (<9000 chars)
const N=process.argv[2],fs=require('fs'),D=__dirname+'/f'+N;fs.mkdirSync(D,{recursive:true});global.window={};require('/home/user/prep/docs/mock-launch/ielts-full/test'+N+'.js');
const T=window.PE_TEST,s=T.speaking,items=[];const add=(id,v,t)=>items.push({id,v,t});
add('s0','M','You will hear a number of different recordings and you will have to answer questions on what you hear. You will hear each recording once only. At the end of the test, you will have two minutes to check your answers.');
T.listening.parts.forEach((p,i)=>{const k=i+1;add('p'+k+'i','M',p.title+'. '+p.intro);if(p.intro2)add('p'+k+'m','M',p.intro2);add('p'+k+'e','M','That is the end of '+p.title+'.');p.script.forEach((x,j)=>add('L'+k+(p.split&&j>=p.split?'b':'a')+'_'+String(j).padStart(3,'0'),x[0],x[1]));});
add('s9','M','That is the end of the listening test. You now have two minutes to check your answers.');
add('x0','F','Good morning. I\u2019m Sarah, your AI examiner for this speaking test. In the first part, I\u2019d like to ask you some questions about yourself.');
s.part1.forEach((q,i)=>add('x1_'+(i+1),'F',q));
add('x2c','F','Now I\u2019m going to give you a topic, and I\u2019d like you to talk about it for one to two minutes. You have one minute to think about what you\u2019re going to say. You can make some notes if you wish. '+s.part2.card);
add('x2g','F','All right. Remember, you have one to two minutes for this, so don\u2019t worry if I stop you. Please start speaking now.');
add('x2f','F',s.part2.follow);add('x3i','F','Thank you. We\u2019ve been talking about '+s.topic+', and I\u2019d like to discuss this topic with you a little more.');
s.part3.forEach((q,i)=>add('x3_'+(i+1),'F',q));add('xt','F','Thank you. Let\u2019s move on.');add('x9','F','Thank you. That is the end of the speaking test.');
fs.writeFileSync(D+'/items.json',JSON.stringify(items));const G=' <#2.5#> ';const ch={};['M','F'].forEach(v=>{let k=1,b=[],len=0;const L=items.filter(x=>x.v===v),tot=L.reduce((a,x)=>a+x.t.length+G.length,0),n=Math.ceil(tot/8800),tgt=tot/n;const fl=()=>{if(b.length){ch[v+k]=b.map(x=>x.id);fs.writeFileSync(D+'/'+v+k+'.txt',b.map(x=>x.t).join(G));console.log(v+k,b.length,'lines',b.map(x=>x.t).join(G).length);k++;b=[];len=0;}};L.forEach(x=>{if(len+x.t.length>tgt+150&&k<n)fl();b.push(x);len+=x.t.length+G.length;});fl();});
fs.writeFileSync(D+'/chunks.json',JSON.stringify(ch));console.log('chars',items.reduce((a,x)=>a+x.t.length+9,0));
