// usage: node make-covers.js <site root> ; draws both covers (1500 x 750) next to this file
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const R=process.argv[2];
(async()=>{const b=await chromium.launch();for(const s of ['dubai','abu-dhabi']){const c=await b.newContext({viewport:{width:1500,height:750},deviceScaleFactor:1});
await c.route('**/*',q=>{const u=new URL(q.request().url()).pathname,f=u==='/cover'?path.join(__dirname,`cover-${s}.html`):path.join(R,u);fs.existsSync(f)?q.fulfill({path:f}):q.abort()});
const p=await c.newPage();await p.goto('http://x.test/cover',{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:path.join(__dirname,`ielts-coaching-${s}-prepeve.jpg`),type:'jpeg',quality:88});await c.close()}await b.close()})();
