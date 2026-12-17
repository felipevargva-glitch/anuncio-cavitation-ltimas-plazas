const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:591},deviceScaleFactor:2});
for(const side of ['front','back']){await p.goto('file://'+__dirname+'/v2.html?side='+side);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(700);await p.screenshot({path:`n_${side}.png`});}
await b.close()})();
