const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1});
for(const a of process.argv.slice(2)){const [id,fmt]=a.split(':');const H=fmt==='story'?1920:1350;
 await p.setViewportSize({width:1080,height:H});await p.goto('file://'+__dirname+`/c.html?id=${id}&fmt=${fmt}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(700);
 await p.screenshot({path:`x_${id}_${fmt}.png`});}
await b.close()})();
