const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'),path=require('path');
const K='/opt/npm-tools/node_modules/katex/dist';
(async()=>{const b=await chromium.launch();
for(const f of process.argv.slice(2)){
const p=await b.newPage({viewport:{width:390,height:844},colorScheme:'light'});
await p.route(/cdnjs\.cloudflare\.com\/ajax\/libs\/KaTeX\/[^/]+\/(.*)$/,async r=>{const m=r.request().url().match(/KaTeX\/[^/]+\/(.*)$/)[1];const fp=path.join(K,m);
 if(fs.existsSync(fp)) r.fulfill({path:fp,contentType:fp.endsWith('.css')?'text/css':fp.endsWith('.js')?'application/javascript':'font/woff2'}); else r.abort();});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/out/'+f);await p.waitForTimeout(800);
await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));
const ov=await p.evaluate(()=>{const W=document.documentElement.clientWidth;return [...document.querySelectorAll('main *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>W+1&&!e.closest('.tw,pre,nav,.diawrap,.scroll,.katex-display,.fx')}).map(e=>e.tagName+'.'+e.className).slice(0,8)});
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
const kd=await p.evaluate(()=>[...document.querySelectorAll('.katex-display')].filter(e=>e.scrollWidth>e.clientWidth+2).length);
const kerr=await p.$$eval('.katex-error',x=>x.map(e=>e.title||e.textContent).slice(0,5));
console.log(f,'scrollW',sw,'overflow:',JSON.stringify(ov),'wideKatex',kd,'katexErr',JSON.stringify(kerr),'errs:',JSON.stringify(errs),'mcq:',await p.$$eval('.mq',x=>x.length),'blanks:',await p.$$eval('input.blank',x=>x.length),'svg:',await p.$$eval('main svg',x=>x.length));
await p.screenshot({path:`/home/claude/fr/${f}-full.png`,fullPage:true});await p.close();}
await b.close()})();
