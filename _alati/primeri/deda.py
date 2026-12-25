import asyncio, sys
from playwright.async_api import async_playwright
from base import A
import random
rr=random.Random(5)
fur="".join(f'<circle cx="{570+i*26+rr.randint(-4,4)}" cy="{348+rr.randint(-6,6)}" r="{rr.randint(22,28)}" fill="url(#f)"/>' for i in range(13))
fur+="".join(f'<circle cx="{575+i*26+rr.randint(-4,4)}" cy="{398+rr.randint(-5,5)}" r="{rr.randint(20,25)}" fill="url(#f)"/>' for i in range(13))
svg = f'''<svg width="1200" height="1200" viewBox="0 0 1200 1200" style="position:absolute;left:0;top:0">
<defs>
<linearGradient id="h" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F24A40"/><stop offset="0.55" stop-color="#D5413A"/><stop offset="1" stop-color="#981C17"/></linearGradient>
<radialGradient id="p" cx="0.38" cy="0.32" r="0.75"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#CDD2D7"/></radialGradient>
<radialGradient id="f" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D6DADF"/></radialGradient>
<filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000" flood-opacity="0.28"/></filter>
</defs>
<g filter="url(#s)" transform="translate(725 375) scale(0.88) rotate(-5) translate(-735 -375)">
<path d="M560 360 C 570 210, 630 70, 730 28 C 850 -10, 985 60, 1045 215 C 1000 170, 940 150, 890 170 C 878 230, 878 300, 885 360 Z" fill="url(#h)"/>
<path d="M650 120 C 700 60, 800 30, 900 70" stroke="#FFFFFF" stroke-opacity="0.2" stroke-width="16" fill="none" stroke-linecap="round"/>
<path d="M890 170 C 940 150, 1000 170, 1045 215" stroke="#6E1411" stroke-opacity="0.35" stroke-width="10" fill="none" stroke-linecap="round"/>
<rect x="556" y="335" width="340" height="80" rx="40" fill="url(#f)"/>
{fur}
<circle cx="1050" cy="238" r="46" fill="url(#p)"/>
<circle cx="1036" cy="222" r="14" fill="#FFFFFF" opacity="0.85"/>
</g></svg>'''
html = f'''<!doctype html><html><head><style>body{{margin:0;background:transparent}}</style></head><body>
<div style="position:relative;width:1200px;height:1200px"><img src="{A}/maskota.png" style="position:absolute;left:0;top:200px;width:976px;height:989px">{svg}</div></body></html>'''
open('/tmp/deda.html','w').write(html)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1200,"height":1200})
        await pg.goto("file:///tmp/deda.html"); await pg.wait_for_timeout(500)
        await pg.screenshot(path="assets/maskota_deda.png", omit_background=True)
        await b.close()
asyncio.run(m())
