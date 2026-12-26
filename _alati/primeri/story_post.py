import sys, os
from base import fonts, A, RED
IMG = os.environ.get("SLIKA")
NASLOV = os.environ.get("NASLOV", "NOVI POST")
W, H = 1080, 1920
s = f'''<!doctype html><html lang="sr"><head><meta charset="utf-8"><style>{fonts()}body{{margin:0}}</style></head><body>
<div style="position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:'Titillium Web',Arial,sans-serif;color:#FFFFFF;background:radial-gradient(circle at 50% 35%,#2c3033 0%,#1E2021 55%,#141516 100%)">
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,0.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,0.035) 1px,transparent 1px);background-size:40px 40px"></div>
<div style="position:absolute;left:0;right:0;top:250px;text-align:center"><span style="background:{RED};border-radius:999px;padding:12px 40px;font-weight:900;font-size:46px;letter-spacing:2px">{NASLOV}</span></div>
<img src="file://{IMG}" style="position:absolute;left:140px;top:380px;width:800px;height:1000px;border-radius:28px;box-shadow:0 30px 70px rgba(0,0,0,0.55);border:4px solid #FFFFFF">
<div style="position:absolute;left:0;right:0;top:1440px;text-align:center;font-weight:700;font-size:50px">Pogledaj na profilu 👆</div>
<div style="position:absolute;left:0;right:0;top:1520px;text-align:center;font-weight:600;font-size:38px;color:#AEB4BA">@e_lager.rs · www.e-lager.rs</div>
</div></body></html>'''
SLIDES = [s]
