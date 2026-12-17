import sys
W,H=1080,int(sys.argv[1]); story=H>1080
k=1.25 if story else 1
pad_top=330 if story else 58
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Pinyon+Script&display=block" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Poppins,sans-serif;color:#efe9e2}}
.c{{position:relative;width:{W}px;height:{H}px;background:#2a211c url(clean_bg.jpg) center/cover}}
.c:before{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,32,27,.35),rgba(40,30,24,.25) 45%,rgba(30,22,18,.45))}}
.in{{position:absolute;inset:0;padding:{pad_top}px 150px 0}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.logo{{width:{int(112*k)}px;height:{int(112*k)}px;border-radius:50%;background:url(logo.png) center/cover}}
.tag{{font-size:{int(15*k)}px;letter-spacing:{int(5*k)}px;color:#c9a27c;font-weight:500}}
.tag b{{color:#e9c9a6;font-weight:700}}
.script{{font-family:'Pinyon Script';font-size:{96 if not story else 100}px;line-height:1;background:linear-gradient(90deg,#b08a63,#e2c29c 55%,#b8916a);-webkit-background-clip:text;color:transparent;margin:{int(64*k)}px 0 0 -8px;padding-right:20px}}
h1{{font-size:{118 if not story else 120}px;font-weight:800;letter-spacing:-2px;line-height:1;margin-top:{int(6*k)}px;color:#f1ece6}}
.rule{{height:1px;background:rgba(201,162,124,.45);margin:{int(38*k)}px 0 {int(24*k)}px}}
.row{{display:flex;justify-content:space-between}}
.lab{{font-size:{int(15*k)}px;letter-spacing:{int(4*k)}px;color:#c9a27c;font-weight:500}}
.big{{font-size:{int(32*k)}px;font-weight:700;line-height:1.2;margin-top:6px}}
.val{{font-family:'Pinyon Script';font-size:{int(76*k)}px;line-height:1;margin-top:2px}}
.card{{margin-top:{int(42*k)}px;background:rgba(32,23,19,.78);border:1px solid rgba(201,162,124,.3);border-radius:22px;padding:{int(38*k)}px {int(40*k)}px {int(30*k)}px;backdrop-filter:blur(6px)}}
.card .lab{{color:#c9a27c}}
.cs{{font-family:'Pinyon Script';font-size:{int(78*k)}px;line-height:1.1;margin:{int(8*k)}px 0 {int(8*k)}px;color:#f3ede6}}
.cs span{{color:#c9a27c}}
.p{{font-size:{int(19*k)}px;line-height:1.55;color:#ddd3c9;font-weight:400}}
.bar{{display:flex;align-items:center;gap:16px;margin-top:{int(20*k)}px}}
.track{{flex:1;height:{int(8*k)}px;border-radius:8px;background:rgba(255,255,255,.12);overflow:hidden}}
.fill{{width:90%;height:100%;background:linear-gradient(90deg,#a98058,#e2c29c)}}
.bar span{{font-size:{int(13*k)}px;letter-spacing:3px;color:#e2c29c;font-weight:600}}
.hr{{height:1px;background:rgba(255,255,255,.14);margin:{int(22*k)}px 0 {int(18*k)}px}}
.cta{{font-size:{int(18*k)}px;font-weight:700;letter-spacing:1px}}
.cta a{{color:#c9a27c;text-decoration:none}}
</style></head><body><div class="c"><div class="in">
<div class="top"><div class="logo"></div><div class="tag"><b>FINAL CALL</b> · LAST SPOTS</div></div>
<div class="script">Last chance to win a</div>
<h1>CAVITATION</h1>
<div class="rule"></div>
<div class="row"><div><div class="lab">PRIZE</div><div class="big">ONE AREA<br>6 SESSIONS</div></div>
<div style="text-align:right"><div class="lab">VALUED AT</div><div class="val">€240</div></div></div>
<div class="card">
<div class="lab">ONLY A FEW SPOTS LEFT</div>
<div class="cs">Don't miss out<span>!</span></div>
<div class="p">Spots are filling fast. This is your last chance to enter{"<br>" if story else " "}and win your cavitation treatment.</div>
<div class="bar"><div class="track"><div class="fill"></div></div><span>ALMOST FULL</span></div>
<div class="hr"></div>
<div class="cta">Enter now · <a>bodyshapewellness.com/reservations</a></div>
</div>
</div></div></body></html>'''
open(sys.argv[2],'w').write(html)
