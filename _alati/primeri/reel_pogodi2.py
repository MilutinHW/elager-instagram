from base import fonts, A, RED, VIBER, PHONE

W, H = 1080, 1920
P = A + "/proizvodi"
CHECK = '<svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg>'


def frame(body):
    return f'''<!doctype html><html lang="sr"><head><meta charset="utf-8"><style>{fonts()}body{{margin:0}}</style></head><body>
<div style="position:relative;width:{W}px;height:{H}px;box-sizing:border-box;background-color:#FFFFFF;background-image:linear-gradient(rgba(30,32,33,0.05) 1px,transparent 1px),linear-gradient(90deg,rgba(30,32,33,0.05) 1px,transparent 1px);background-size:40px 40px;color:#1E2021;font-family:'Titillium Web',Arial,sans-serif;overflow:hidden">
<img src="{A}/logo.png" style="position:absolute;left:64px;top:110px;width:460px;height:79px;object-fit:contain;object-position:left center">
<div style="position:absolute;left:0;right:0;top:216px;height:3px;background:{RED}"></div>
{body}
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:#161616;border-top:3px solid {RED};display:flex;align-items:center;justify-content:center;font-weight:700;font-size:40px;color:#FFFFFF">www.e-lager.rs</div>
</div></body></html>'''


def intro():
    return frame(f'''
<div style="position:absolute;left:64px;top:270px;background:{RED};color:#FFFFFF;border-radius:999px;padding:8px 30px;font-weight:700;font-size:34px;letter-spacing:1px">KVIZ ZA MAJSTORE #2</div>
<div style="position:absolute;left:64px;top:360px;font-weight:900;font-size:190px;line-height:0.9;text-transform:uppercase">Pogodi<br><span style="color:{RED}">ležaj!</span></div>
<div style="position:absolute;left:64px;top:740px;width:560px;font-weight:600;font-size:46px;line-height:1.25;color:#4A4F54">3 dela, 3 sekunde za svaki. Koliko ćeš pogoditi?</div>
<img src="{A}/maskota_misli.png" style="position:absolute;left:280px;top:900px;width:860px;height:860px;object-fit:contain">
''')


def rnd(n, img, options, correct, fact, count=None):
    opts = ""
    for i, (letter, text) in enumerate(zip("ABC", options)):
        if count is None and i == correct:
            bg, fg, lbg, lfg, extra = "#2E8B57", "#FFFFFF", "#FFFFFF", "#2E8B57", CHECK
        elif count is None:
            bg, fg, lbg, lfg, extra = "#F2F3F4", "#9AA0A6", "#DADDE0", "#9AA0A6", ""
        else:
            bg, fg, lbg, lfg, extra = "#1E2021", "#FFFFFF", RED, "#FFFFFF", ""
        opts += f'''<div style="height:118px;border-radius:22px;background:{bg};display:flex;align-items:center;gap:28px;padding:0 30px;box-sizing:border-box">
<div style="flex-shrink:0;width:78px;height:78px;border-radius:50%;background:{lbg};color:{lfg};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:44px">{letter}</div>
<div style="flex:1;font-weight:700;font-size:46px;color:{fg}">{text}</div>{extra}</div>'''
    if count is not None:
        badge = f'<div style="position:absolute;right:64px;top:250px;width:170px;height:170px;border-radius:50%;background:{RED};color:#FFFFFF;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:110px;box-shadow:0 12px 30px rgba(213,65,58,0.35)">{count}</div>'
        bottom = f'<div style="position:absolute;left:64px;right:64px;top:1610px;text-align:center;font-weight:700;font-size:40px;color:#6B7075">Napiši odgovor u komentar!</div>'
    else:
        badge = f'<img src="{A}/maskota_palac.png" style="position:absolute;right:20px;top:226px;width:270px;height:270px;object-fit:contain">'
        bottom = f'<div style="position:absolute;left:64px;right:64px;top:1590px;background:#1E2021;border-radius:18px;padding:20px 30px;box-sizing:border-box;font-weight:600;font-size:36px;line-height:1.3;color:#FFFFFF">{fact}</div>'
    return frame(f'''
<div style="position:absolute;left:64px;top:262px;font-weight:700;font-size:38px;color:#6B7075">RUNDA {n} / 3</div>
<div style="position:absolute;left:64px;top:310px;font-weight:900;font-size:84px;line-height:1;text-transform:uppercase">Koji je <span style="color:{RED}">ovo?</span></div>
{badge}
<div style="position:absolute;left:140px;top:470px;width:800px;height:680px;background:#FFFFFF;border:2px solid #DADDE0;border-radius:28px;box-shadow:0 18px 40px rgba(0,0,0,0.08);display:flex;align-items:center;justify-content:center"><img src="{P}/{img}.png" style="width:640px;height:640px;object-fit:contain"></div>
<div style="position:absolute;left:64px;right:64px;top:1185px;display:flex;flex-direction:column;gap:18px">{opts}</div>
{bottom}
''')


def outro():
    return frame(f'''
<div style="position:absolute;left:64px;top:280px;font-weight:900;font-size:120px;line-height:0.95;text-transform:uppercase">Koliko si<br><span style="color:{RED}">pogodio?</span></div>
<div style="position:absolute;left:64px;top:540px;width:600px;font-weight:600;font-size:46px;line-height:1.25;color:#4A4F54">Napiši u komentar: 1/3, 2/3 ili 3/3</div>
<div style="position:absolute;left:64px;right:64px;top:700px;height:250px;box-sizing:border-box;background:#1E2021;border:12px solid #9AA0A6;border-radius:22px;padding:0 0 0 48px;display:flex;flex-direction:column;justify-content:center">
<div style="font-weight:600;font-size:44px;color:#AEB4BA">Sve ovo naći ćeš na:</div>
<div style="font-weight:900;font-size:120px;line-height:1.05;color:{RED}">e-lager.rs</div></div>
<div style="position:absolute;left:64px;top:1010px;width:520px;height:90px;box-sizing:border-box;background:#645CA7;border-radius:999px;padding:0 30px;display:flex;align-items:center;gap:18px">{VIBER}<div style="font-weight:700;font-size:38px;color:#FFFFFF">VIBER 066 574 4628</div></div>
<div style="position:absolute;left:64px;top:1120px;width:520px;height:90px;box-sizing:border-box;background:#459A61;border-radius:999px;padding:0 30px;display:flex;align-items:center;gap:18px">{PHONE}<div style="font-weight:700;font-size:38px;color:#FFFFFF">POZOVI 066 574 4628</div></div>
<img src="{A}/maskota_paket_bela.png" style="position:absolute;left:420px;top:1130px;width:620px;height:620px;object-fit:contain;mix-blend-mode:multiply">
''')


ROUNDS = [
    ("buricasti", ["Cilindrično-valjkasti", "Buričasti (sferni)", "Konusno-valjkasti"], 1,
     "Buričasti (222xx, 223xx): dva reda valjaka, nosi velika opterećenja i trpi nagib vratila."),
    ("iglicasti", ["Igličasti HK", "Klizna čaura", "Linearni ležaj"], 0,
     "Igličasti HK: tanka čaura sa iglicama – za mesta gde nema prostora za običan ležaj."),
    ("ucp", ["Kućište SN", "Jedinica UCF", "Jedinica UCP"], 2,
     "Jedinica UCP: kućište sa stopom i ležaj UC u kompletu, pričvršćuje se sa dva zavrtnja."),
]

# (html, trajanje u s, zvuk na početku: None | 'tick' | 'ding')
SCENES = [(intro(), 2.6, None)]
for i, (img, opts, c, fact) in enumerate(ROUNDS, 1):
    for k in (3, 2, 1):
        SCENES.append((rnd(i, img, opts, c, fact, count=k), 1.0, "tick"))
    SCENES.append((rnd(i, img, opts, c, fact), 2.4, "ding"))
SCENES.append((outro(), 3.5, None))
SLIDES = [s[0] for s in SCENES]
