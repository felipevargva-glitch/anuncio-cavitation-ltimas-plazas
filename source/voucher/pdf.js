const {chromium}=require('playwright');
const MM=210/1240; // mm per layout px
(async()=>{const b=await chromium.launch();const p=await b.newPage();
const [name,B,S]=[process.argv[2],+process.argv[3],+process.argv[4]];
for(const side of ['front','back']){
 await p.setViewportSize({width:Math.ceil(1240+2*(B+S)),height:Math.ceil(591+2*(B+S))});
 await p.goto('file://'+__dirname+`/v.html?v=25&side=${side}&print=1&bleed=${B}&slug=${S}`);
 await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);await p.evaluate(()=>svgText());await p.waitForTimeout(200);
 await p.emulateMedia({media:'screen'});
 const w=(1240+2*(B+S))*MM,h=(591+2*(B+S))*MM;
 await p.addStyleTag({content:`@page{size:${w}mm ${h}mm;margin:0}html,body{-webkit-print-color-adjust:exact;print-color-adjust:exact}`});
 await p.pdf({path:`${name}_${side}.pdf`,width:w+'mm',height:h+'mm',printBackground:true,scale:MM/(25.4/96),pageRanges:'1',margin:{top:0,left:0,right:0,bottom:0}});
}
await b.close()})();
