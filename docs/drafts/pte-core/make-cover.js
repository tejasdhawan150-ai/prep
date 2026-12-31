// usage: node make-cover.js <site root> ; draws cover.html and saves pte-core-coaching-prepeve.jpg next to it (1500 x 844)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const R=process.argv[2];
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1500,height:844},deviceScaleFactor:1});
await c.route('**/*',q=>{const u=new URL(q.request().url()).pathname,f=u==='/cover'?path.join(__dirname,'cover.html'):path.join(R,u);fs.existsSync(f)?q.fulfill({path:f}):q.abort()});
const p=await c.newPage();await p.goto('http://x.test/cover',{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:path.join(__dirname,'pte-core-coaching-prepeve.jpg'),type:'jpeg',quality:90});await b.close()})();
