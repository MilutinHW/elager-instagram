from base import fonts, A, RED, VIBER, PHONE

W, H = 1080, 1920


def frame(tag, title_html, body, mascot=True):
    m = f'<img src="{A}/maskota.png" style="position:absolute;left:560px;top:1250px;width:520px;height:527px;object-fit:contain">' if mascot else ''
    return f'''<!doctype html><html lang="sr"><head><meta charset="utf-8"><style>{fonts()}body{{margin:0}}</style></head><body>
<div style="position:relative;width:{W}px;height:{H}px;background-color:#FFFFFF;background-image:linear-gradient(rgba(30,32,33,0.05) 1px,transparent 1px),linear-gradient(90deg,rgba(30,32,33,0.05) 1px,transparent 1px);background-size:40px 40px;color:#1E2021;font-family:'Titillium Web',Arial,sans-serif;overflow:hidden">
<img src="{A}/logo.png" style="position:absolute;left:64px;top:200px;width:420px;height:72px;object-fit:contain;object-position:left center">
<div style="position:absolute;left:0;right:0;top:300px;height:4px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:350px;background:{RED};color:#FFFFFF;border-radius:999px;padding:8px 30px;font-weight:700;font-size:34px;letter-spacing:1px">{tag}</div>
<div style="position:absolute;left:64px;right:64px;top:430px;font-weight:900;font-size:104px;line-height:0.98;text-transform:uppercase">{title_html}</div>
{body}
{m}
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:#161616;border-top:3px solid {RED};display:flex;align-items:center;justify-content:center;font-weight:700;font-size:42px;color:#FFFFFF">www.e-lager.rs</div>
</div></body></html>'''


def row(num, bg, fg, title, text):
    return f'''<div style="display:flex;align-items:center;gap:28px">
<div style="flex-shrink:0;width:96px;height:96px;border-radius:20px;background:{bg};color:{fg};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:50px">{num}</div>
<div><div style="font-weight:700;font-size:44px;line-height:1.1;text-transform:uppercase">{title}</div><div style="font-weight:600;font-size:34px;line-height:1.25;color:#4A4F54">{text}</div></div></div>'''


def rows(items, top=700, gap=34, right=64):
    return f'<div style="position:absolute;left:64px;right:{right}px;top:{top}px;display:flex;flex-direction:column;gap:{gap}px">{"".join(items)}</div>'


def viber_btn(top, left=64, w=560):
    return f'''<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:96px;box-sizing:border-box;background:#645CA7;border-radius:999px;padding:0 34px;display:flex;align-items:center;gap:18px">{VIBER}<div style="font-weight:700;font-size:40px;color:#FFFFFF">VIBER 066 574 4628</div></div>'''


def phone_btn(top, left=64, w=560):
    return f'''<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:96px;box-sizing:border-box;background:#459A61;border-radius:999px;padding:0 34px;display:flex;align-items:center;gap:18px">{PHONE}<div style="font-weight:700;font-size:40px;color:#FFFFFF">POZOVI 066 574 4628</div></div>'''


firme = frame("ZA FIRME", f'Nabavka za<br><span style="color:{RED}">vašu firmu</span>',
    rows([
        row("1", "#E0A100", "#1E2021", "Pošaljite spisak", "oznake, mere ili sliku dela"),
        row("2", "#0057B8", "#FFFFFF", "Dobijete ponudu", "cene, stanje i rok isporuke"),
        row("3", "#2E8B57", "#FFFFFF", "Isporuka na adresu", "brzom poštom, cela Srbija"),
    ], top=700) +
    f'''<div style="position:absolute;left:64px;right:64px;top:1130px;background:#F2F3F4;border:2px solid #DADDE0;border-radius:18px;padding:22px 30px;box-sizing:border-box">
<div style="font-weight:700;font-size:36px;line-height:1.3">Plaćanje po predračunu, račun na firmu.<br><span style="color:{RED}">Redovna nabavka – posebni uslovi.</span></div></div>''' +
    viber_btn(1380, w=500))

kupovina = frame("KAKO KUPITI", f'Poruči za<br><span style="color:{RED}">par klikova</span>',
    rows([
        row("1", "#E0A100", "#1E2021", "Ukucaj oznaku", "npr. 6205-2RS ili mere 25×52×15"),
        row("2", "#0057B8", "#FFFFFF", "Izaberi", "zaptivke, zazor, kvalitet, brend"),
        row("3", "#2E8B57", "#FFFFFF", "Dodaj u korpu", "od 6 kom −5%, preko 15 kom −10%"),
        row("4", RED, "#FFFFFF", "Poruči", "bez registracije"),
    ], top=680, gap=30) +
    f'''<div style="position:absolute;left:64px;top:1300px;width:500px;font-weight:700;font-size:38px;line-height:1.25">Ne znaš oznaku?<br><span style="color:{RED}">Pošalji sliku na Viber.</span></div>''')

teme = ["Šta znači 6205-2RS C3", "ZZ, 2RS ili otvoren", "Kako izmeriti ležaj", "Semering 40×62×8", "UCP ili UCF kućište", "C3 ili CN zazor"]
lista = "".join(f'<div style="display:flex;align-items:center;gap:20px;font-weight:700;font-size:40px"><div style="width:20px;height:20px;border-radius:50%;background:{RED}"></div>{t}</div>' for t in teme)
skola = frame("ŠKOLA LEŽAJEVA", f'Nova lekcija<br><span style="color:{RED}">svake subote</span>',
    f'''<div style="position:absolute;left:64px;right:64px;top:690px;box-sizing:border-box;background:#1E2021;border:12px solid #9AA0A6;border-radius:22px;padding:34px 44px;color:#FFFFFF">
<div style="font-weight:600;font-size:34px;color:#AEB4BA;margin-bottom:18px">Teme Škole ležajeva:</div>
<div style="display:flex;flex-direction:column;gap:14px;color:#FFFFFF">{lista.replace('#1E2021','#FFFFFF')}</div></div>
<div style="position:absolute;left:64px;top:1330px;width:480px;font-weight:700;font-size:38px;line-height:1.25">Sačuvaj lekcije i<br><span style="color:{RED}">pitaj šta te zanima.</span></div>''')

isporuka = frame("ISPORUKA", f'Stiže za<br><span style="color:{RED}">1–3 dana</span>',
    rows([
        row("✓", "#2E8B57", "#FFFFFF", "Cela Srbija", "šaljemo brzom poštom"),
        row("✓", "#0057B8", "#FFFFFF", "1–3 radna dana", "od porudžbine do tvojih vrata"),
        row("✓", "#E0A100", "#1E2021", "Sigurno spakovano", "ležajevi stižu zaštićeni"),
    ], top=700) +
    f'''<div style="position:absolute;left:64px;top:1180px;width:520px;font-weight:700;font-size:38px;line-height:1.25">30.000+ proizvoda<br><span style="color:{RED}">na jednom mestu.</span></div>''')

kontakt = frame("KONTAKT", f'Tu smo za<br><span style="color:{RED}">svako pitanje</span>',
    viber_btn(700, w=600) + phone_btn(820, w=600) +
    f'''<div style="position:absolute;left:64px;top:950px;width:600px;height:96px;box-sizing:border-box;background:#1E2021;border-radius:999px;padding:0 34px;display:flex;align-items:center;font-weight:700;font-size:40px;color:#FFFFFF">office@e-lager.rs</div>
<div style="position:absolute;left:64px;top:1080px;width:600px;height:96px;box-sizing:border-box;background:{RED};border-radius:999px;padding:0 34px;display:flex;align-items:center;font-weight:700;font-size:40px;color:#FFFFFF">www.e-lager.rs</div>
<div style="position:absolute;left:64px;top:1250px;width:500px;font-weight:700;font-size:38px;line-height:1.25">Pošalji sliku ležaja –<br><span style="color:{RED}">mi nađemo pravi.</span></div>''')

SLIDES = [firme, kupovina, skola, isporuka, kontakt]
