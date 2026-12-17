const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const t of ['amanda','jules','michelle','detox','ear']){await p.goto('file://'+__dirname+'/cov.html?t='+t);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(900);await p.screenshot({path:`o_${t}.png`});}
await b.close()})();
