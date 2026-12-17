const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:591},deviceScaleFactor:2});
for(const a of process.argv.slice(2)){const [v,side]=a.split(':');await p.goto('file://'+__dirname+'/v.html?v='+v+'&side='+side);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
await p.screenshot({path:`out_${v}_${side}.png`});}
await b.close()})();
