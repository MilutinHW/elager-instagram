"""Zajednički šablon za Instagram slajdove HANDLER WEST (1080x1350, stil Škole ležajeva)."""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
A = f"file://{ROOT}/assets"
F = f"file://{ROOT}/node_modules/@fontsource/titillium-web/files"
RED = "#D5413A"

ARROW_W = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"></path><path d="M13 6l6 6-6 6"></path></svg>'
ARROW_R = ARROW_W.replace('#FFFFFF', RED)
VIBER = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.6A8.4 8.4 0 1 1 21 11.5z"></path></svg>'
PHONE = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"></path></svg>'


def fonts():
    out = []
    for w in (400, 600, 700, 900):
        out.append(
            f"@font-face{{font-family:'Titillium Web';font-weight:{w};src:url({F}/titillium-web-latin-ext-{w}-normal.woff2) format('woff2');unicode-range:U+0100-02AF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF;}}"
            f"@font-face{{font-family:'Titillium Web';font-weight:{w};src:url({F}/titillium-web-latin-{w}-normal.woff2) format('woff2');}}"
        )
    return "".join(out)


def footer():
    tile = '<div style="background:#FFFFFF;border-radius:10px;height:64px;padding:0 18px;box-sizing:border-box;display:flex;align-items:center"><img src="{src}" style="width:{w}px;height:{h}px;object-fit:contain"></div>'
    return f'''<div style="position:absolute;left:0;right:0;bottom:0;height:120px;box-sizing:border-box;padding:0 64px;background:#161616;border-top:3px solid {RED};display:flex;align-items:center;justify-content:space-between">
<div style="display:flex;align-items:center;gap:14px">
<div style="font-weight:700;font-size:20px;letter-spacing:3px;color:#9AA0A6">BRENDOVI</div>
{tile.format(src=A+'/skf.png', w=96, h=46)}{tile.format(src=A+'/fag.png', w=118, h=40)}{tile.format(src=A+'/timken.png', w=150, h=31)}
</div>
<div style="font-weight:700;font-size:30px;color:#FFFFFF">www.e-lager.rs</div>
</div>'''


def page(body, n, total, w=1080, h=1350, header=True):
    head = ""
    if header:
        head = f'''<img src="{A}/logo.png" style="position:absolute;left:64px;top:40px;width:460px;height:79px;object-fit:contain;object-position:left center">
<div style="position:absolute;right:64px;top:58px;font-weight:700;font-size:30px;color:#6B7075">{n} / {total}</div>
<div style="position:absolute;left:0;right:0;top:146px;height:3px;background:{RED}"></div>'''
    return f'''<!doctype html><html lang="sr"><head><meta charset="utf-8"><style>{fonts()}body{{margin:0}}</style></head><body>
<div style="position:relative;width:{w}px;height:{h}px;box-sizing:border-box;background-color:#FFFFFF;background-image:linear-gradient(rgba(30,32,33,0.05) 1px,transparent 1px),linear-gradient(90deg,rgba(30,32,33,0.05) 1px,transparent 1px);background-size:40px 40px;color:#1E2021;font-family:'Titillium Web',Arial,sans-serif;overflow:hidden">
{head}
{body}
{footer()}
</div></body></html>'''


def board(inner, left=64, top=240, width=952, height=330, extra=""):
    return f'<div style="position:absolute;left:{left}px;top:{top}px;width:{width}px;height:{height}px;box-sizing:border-box;background:#1E2021;border:12px solid #9AA0A6;border-radius:22px;box-shadow:0 18px 40px rgba(0,0,0,0.25);{extra}">{inner}</div>'


def mascot_big():
    return f'<img src="{A}/maskota.png" style="position:absolute;left:470px;top:572px;width:600px;height:608px;object-fit:contain">'


def mascot_small(left=812, top=330):
    return f'<img src="{A}/maskota.png" style="position:absolute;left:{left}px;top:{top}px;width:240px;height:243px;object-fit:contain">'


def item(chip, chip_bg, chip_fg, title, text, chip_size=46):
    return f'''<div style="display:flex;align-items:center;gap:26px">
<div style="flex-shrink:0;width:120px;height:82px;border-radius:14px;background:{chip_bg};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:{chip_size}px;color:{chip_fg}">{chip}</div>
<div style="display:flex;flex-direction:column"><div style="font-weight:700;font-size:34px;text-transform:uppercase">{title}</div><div style="font-weight:600;font-size:27px;line-height:1.25;color:#4A4F54">{text}</div></div>
</div>'''


def next_hint(text, bottom=150):
    return f'''<div style="position:absolute;left:64px;bottom:{bottom}px;display:flex;align-items:center;gap:18px">
<div style="font-weight:700;font-size:30px;color:#1E2021">{text}</div>
<div style="width:56px;height:56px;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center">{ARROW_W}</div></div>'''


def swipe_btn(bottom=150):
    return f'''<div style="position:absolute;left:64px;bottom:{bottom}px;background:{RED};border-radius:999px;padding:8px 8px 8px 34px;display:flex;align-items:center;gap:22px">
<div style="font-weight:700;font-size:28px;letter-spacing:1px;color:#FFFFFF">PREVUCI</div>
<div style="width:56px;height:56px;border-radius:50%;background:#FFFFFF;display:flex;align-items:center;justify-content:center">{ARROW_R}</div></div>'''


def contact_buttons(top=974):
    return f'''<div style="position:absolute;left:64px;top:{top}px;width:400px;height:66px;box-sizing:border-box;background:#645CA7;border-radius:999px;padding:0 24px;display:flex;align-items:center;gap:14px">{VIBER}<div style="font-weight:700;font-size:28px;color:#FFFFFF">VIBER 066 574 4628</div></div>
<div style="position:absolute;left:64px;top:{top+80}px;width:400px;height:66px;box-sizing:border-box;background:#459A61;border-radius:999px;padding:0 24px;display:flex;align-items:center;gap:14px">{PHONE}<div style="font-weight:700;font-size:28px;color:#FFFFFF">POZOVI 066 574 4628</div></div>'''


def tag(text, top=172):
    return f'<div style="position:absolute;left:64px;top:{top}px;background:{RED};color:#FFFFFF;border-radius:999px;padding:6px 26px;font-weight:700;font-size:26px;letter-spacing:1px">{text}</div>'
