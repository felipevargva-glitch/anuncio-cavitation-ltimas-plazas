const {chromium}=require('playwright');const fs=require('fs');
(async()=>{fs.mkdirSync('cf',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/card.html?t=0');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(let n=0;n<84;n++){await p.goto('file://'+__dirname+'/card.html?t='+(n/30));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`cf/${String(n).padStart(3,'0')}.png`});}
await b.close()})();
