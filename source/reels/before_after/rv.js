const {chromium}=require('playwright');const fs=require('fs');
const [a,b]=[+process.argv[2],+process.argv[3]];
(async()=>{fs.mkdirSync('of',{recursive:true});const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/ov.html?t=0');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(let n=a;n<b;n++){await p.goto('file://'+__dirname+'/ov.html?t='+(n/30));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`of/${String(n).padStart(4,'0')}.png`,omitBackground:true});}
await br.close()})();
