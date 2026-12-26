import sys; sys.path.insert(0,'/home/claude/ig')
from base import fonts, A, RED, VIBER, PHONE
html=f'''<!doctype html><html lang="sr"><head><meta charset="utf-8"><style>{fonts()}
body{{margin:0}} #root{{position:relative;width:1080px;height:1920px;overflow:hidden;background-color:#fff;background-image:linear-gradient(rgba(30,32,33,0.05) 1px,transparent 1px),linear-gradient(90deg,rgba(30,32,33,0.05) 1px,transparent 1px);background-size:40px 40px;color:#1E2021;font-family:'Titillium Web',Arial,sans-serif}}
#c{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
.abs{{position:absolute;opacity:0}}
.tag{{display:inline-block;background:{RED};color:#fff;border-radius:999px;padding:8px 30px;font-weight:700;font-size:34px;letter-spacing:1px}}
.h{{font-weight:900;font-size:104px;line-height:0.95;text-transform:uppercase;margin-top:22px}}
.card{{left:64px;right:64px;top:1330px;background:#1E2021;border-radius:26px;padding:34px 40px;box-sizing:border-box;color:#fff;box-shadow:0 20px 50px rgba(0,0,0,0.25)}}
#dots span,#vtabs span{{display:inline-block}}
#dots span{{width:44px;height:8px;border-radius:4px;margin-right:10px}}
#vtabs span{{border-radius:999px;padding:8px 34px;font-weight:900;font-size:40px;margin-right:16px}}
.chip{{display:flex;align-items:center;gap:26px;background:#F2F3F4;border:2px solid #DADDE0;border-radius:20px;padding:22px 30px;margin-bottom:22px;opacity:0}}
.chip b{{flex-shrink:0;min-width:150px;text-align:center;background:#1E2021;color:#fff;border-radius:14px;padding:10px 18px;font-weight:900;font-size:46px}}
.chip span{{font-weight:600;font-size:38px;line-height:1.2;color:#4A4F54}}
</style></head><body><div id="root">
<canvas id="c" width="1080" height="1920"></canvas>
<img src="{A}/logo.png" style="position:absolute;left:64px;top:110px;width:460px;height:79px;object-fit:contain;object-position:left center">
<div style="position:absolute;left:0;right:0;top:216px;height:3px;background:{RED}"></div>
<div id="hook" class="abs" style="left:64px;top:262px"><span class="tag">6205-2RS · KUGLIČNI LEŽAJ</span><div class="h">Šta je<br><span style="color:{RED}">unutra?</span></div></div>
<div id="t5" class="abs" style="left:64px;top:262px"><span class="tag">KUGLIČNI LEŽAJ</span><div class="h" style="font-size:92px">5 <span style="color:{RED}">delova</span></div></div>
<div id="t3" class="abs" style="left:64px;top:262px"><span class="tag">ISTI LEŽAJ</span><div class="h" style="font-size:92px">3 <span style="color:{RED}">varijante</span></div></div>
<div id="badge" class="abs" style="width:92px;height:92px;border-radius:50%;background:{RED};color:#fff;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:58px;box-shadow:0 10px 26px rgba(213,65,58,0.45);border:5px solid #fff"></div>
<div id="card" class="abs card"><div id="dots" style="margin-bottom:20px"></div>
<div style="display:flex;align-items:center;gap:24px"><div id="cn" style="flex-shrink:0;width:84px;height:84px;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:52px"></div><div id="ct" style="font-weight:900;font-size:62px;line-height:1"></div></div>
<div id="cd" style="margin-top:18px;font-weight:600;font-size:38px;line-height:1.25;color:#D6D9DC"></div></div>
<div id="vcard" class="abs card" style="background:#fff;color:#1E2021;border:2px solid #DADDE0"><div id="vtabs" style="margin-bottom:24px"></div>
<div style="display:flex;align-items:baseline;gap:20px"><div id="vn" style="font-weight:900;font-size:84px;line-height:1;color:{RED}"></div><div id="vs" style="font-weight:700;font-size:36px;color:#6B7075"></div></div>
<div id="vd" style="margin-top:14px;font-weight:600;font-size:38px;line-height:1.25;color:#4A4F54"></div></div>
<div id="extra" class="abs" style="left:64px;right:64px;top:262px"><span class="tag">JOŠ U OZNACI</span>
<div style="margin-top:880px">
<div id="x1" class="chip"><b>C3</b><span>veći unutrašnji zazor – za elektromotore i toplotu</span></div>
<div id="x2" class="chip"><b>M</b><span>kavez od mesinga umesto čeličnog lima</span></div>
<div id="x3" class="chip"><b>TN9</b><span>kavez od poliamida – tiši rad</span></div></div></div>
<div id="outro" class="abs" style="left:0;right:0;top:0;height:1920px">
<div style="position:absolute;left:64px;top:262px"><span class="tag">6205-2RS = 25 × 52 × 15 mm</span></div>
<div style="position:absolute;left:64px;right:64px;top:900px;height:250px;box-sizing:border-box;background:#1E2021;border:12px solid #9AA0A6;border-radius:22px;padding:0 0 0 48px;display:flex;flex-direction:column;justify-content:center"><div style="font-weight:600;font-size:44px;color:#AEB4BA">Sve varijante naći ćeš na:</div><div style="font-weight:900;font-size:120px;line-height:1.05;color:{RED}">e-lager.rs</div></div>
<div style="position:absolute;left:64px;top:1200px;width:520px;height:90px;box-sizing:border-box;background:#645CA7;border-radius:999px;padding:0 30px;display:flex;align-items:center;gap:18px">{VIBER}<div style="font-weight:700;font-size:38px;color:#fff">VIBER 066 574 4628</div></div>
<div style="position:absolute;left:64px;top:1310px;width:520px;height:90px;box-sizing:border-box;background:#459A61;border-radius:999px;padding:0 30px;display:flex;align-items:center;gap:18px">{PHONE}<div style="font-weight:700;font-size:38px;color:#fff">POZOVI 066 574 4628</div></div>
<div style="position:absolute;left:64px;top:1430px;width:500px;font-weight:600;font-size:36px;color:#6B7075">Sačuvaj da ti bude pri ruci 📌</div>
<img id="bird" src="{A}/maskota_kljuc.png" style="position:absolute;left:560px;top:1180px;width:540px;height:540px;object-fit:contain;opacity:0"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:#161616;border-top:3px solid {RED};display:flex;align-items:center;justify-content:center;font-weight:700;font-size:40px;color:#fff">www.e-lager.rs</div>
</div><script src="bundle.js"></script></body></html>'''
open('/home/claude/reel3d/index.html','w').write(html)
