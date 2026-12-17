const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [car,N] of [['A',6],['B',7]]) for(let n=1;n<=N;n++){await p.goto('file://'+__dirname+`/car.html?car=${car}&n=${n}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({path:`car_${car}_${n}.png`});}
await b.close()})();
