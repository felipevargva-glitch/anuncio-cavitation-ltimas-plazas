const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/reel6.html');const ev=await p.evaluate(()=>window.events());require('fs').writeFileSync('ev6.json',JSON.stringify(ev));console.log(ev.join(' '));await b.close()})();
