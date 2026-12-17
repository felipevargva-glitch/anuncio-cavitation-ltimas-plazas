const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/'+(process.env.PAGE||'reel.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
const fps=30, total=+(process.env.TOTAL||45.87), only=process.argv[2];
let list= only? only.split(',').map(Number) : [...Array(Math.round(total*fps)).keys()].map(i=>i/fps);
const S=+process.argv[3]||0,E=+process.argv[4]||list.length; let k=S; list=list.slice(S,E);for(const t of list){await p.evaluate(t=>render(t),t);
 await p.screenshot({path: only? `test_${t}.png` : `${process.env.OUT||'frames'}/${String(k).padStart(5,'0')}.png`,omitBackground:true});k++;}
await b.close()})();
