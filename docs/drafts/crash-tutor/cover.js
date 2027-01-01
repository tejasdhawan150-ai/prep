// Two cover pictures, 1500 x 844, made on this machine from photos already on the site (no image credits used)
const {chromium}=require('playwright'),fs=require('fs');const L=__dirname+'/../../../assets/';
const b64=(f,t)=>`data:${t};base64,`+fs.readFileSync(f).toString('base64');
const C=[
 {out:'ielts-crash-course-prepeve',src:'how-long-to-prepare-for-ielts-prepeve.jpg',x:884,scale:1.17,dy:0,l1:'IELTS',l2:'Crash Course',pill:'10 Hours, 1-on-1',sub:'Your weakest modules, before your exam',wave:610},
 {out:'online-ielts-tutor-prepeve',src:'ielts-retake-prepeve.jpg',x:812,scale:1.09,dy:0,l1:'Online',l2:'IELTS Tutor',pill:'Private, 1-on-1',sub:'One student, one trainer',wave:650}];
(async()=>{const b=await chromium.launch();for(const c of C){const p=await b.newPage({viewport:{width:1500,height:844}});
const w=(1500-c.x)*c.scale;
await p.setContent(`<style>@font-face{font-family:J;src:url(${b64(L+'fonts/jakarta.woff2','font/woff2')});font-weight:200 800}
*{margin:0;box-sizing:border-box}body{width:1500px;height:844px;background:#fff;font-family:J;color:#07163A;position:relative;overflow:hidden}
.ph{position:absolute;right:0;top:0;width:${w}px;height:844px;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 26%)}
.ph img{position:absolute;right:0;top:${c.dy}px;height:${844*c.scale}px;width:${1500*c.scale}px}
svg.w{position:absolute;inset:0}.lg{position:absolute;left:66px;top:52px;display:flex;align-items:center;gap:16px;font:600 40px J;letter-spacing:.02em}.lg img{width:72px;height:72px}
h1{position:absolute;left:66px;top:206px;font:800 106px/1.04 J;letter-spacing:-.035em}
.pl{position:absolute;left:60px;top:448px;background:#DC1428;color:#fff;border-radius:28px;padding:12px 34px 16px;font:800 62px/1.15 J;letter-spacing:-.02em}
.sb{position:absolute;left:68px;top:574px;font:600 35px/1.3 J;letter-spacing:-.01em}</style>
<div class="ph"><img src="${b64(L+'img/'+c.src,'image/jpeg')}"></div>
<svg class="w" viewBox="0 0 1500 844"><path d="M0 742 C300 690 560 800 860 782 C1140 764 1330 690 1500 ${c.wave} V844 H0Z" fill="#DC1428"/><path d="M0 776 C300 716 560 838 880 820 C1160 800 1350 740 1500 ${c.wave+56} V844 H0Z" fill="#07225A"/></svg>
<div class="lg"><img src="${b64(L+'img/mark.svg','image/svg+xml')}">PREPEVE</div><h1>${c.l1}<br>${c.l2}</h1><div class="pl">${c.pill}</div><div class="sb">${c.sub}</div>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:`${__dirname}/${c.out}.jpg`,type:'jpeg',quality:88});await p.close()}await b.close()})();
