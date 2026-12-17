const {chromium}=require('playwright');const MM=210/1240;
(async()=>{const b=await chromium.launch();const p=await b.newPage();const [name,B,S]=[process.argv[2],+process.argv[3],+process.argv[4]];
for(const side of ['front','back']){const TW=1240+2*(B+S),TH=591+2*(B+S);
 await p.setViewportSize({width:Math.ceil(TW),height:Math.ceil(TH)});
 await p.goto('file://'+__dirname+`/don.html?plogo=phoenix_logo_sq.png&side=${side}&bleed=${B}&slug=${S}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
 await p.addStyleTag({content:`@page{size:${TW*MM}mm ${TH*MM}mm;margin:0}`});
 await p.pdf({path:`${name}_${side}.pdf`,width:TW*MM+'mm',height:TH*MM+'mm',printBackground:true,scale:MM/(25.4/96),pageRanges:'1'});}
await b.close()})();
