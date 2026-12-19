from base import *

T = 4
RED = "#D5413A"

s1 = page(f'''
{tag("ŠKOLA LEŽAJEVA #7")}
{board(f"""
<div style="font-weight:600;font-size:36px;color:#AEB4BA">Kuglični ležajevi:</div>
<div style="font-weight:900;font-size:112px;line-height:1.05;color:#FFFFFF"><span style="color:#4C9BFF">62xx</span> <span style="font-size:60px;color:#AEB4BA">ili</span> <span style="color:#F0B429">63xx</span></div>
""", extra="padding:0 0 0 52px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center")}
{mascot_big()}
<div style="position:absolute;left:64px;top:618px;font-weight:900;font-size:92px;line-height:0.95;text-transform:uppercase">Laka ili<br>srednja<br><span style="color:{RED}">serija?</span></div>
<div style="position:absolute;left:64px;top:910px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:932px;width:400px;font-weight:600;font-size:30px;line-height:1.3;color:#4A4F54">Ista rupa za osovinu – a ležaj nije isti.</div>
{swipe_btn(bottom=140)}
''', 1, T)

def cell(big, c, small, fs=96):
    return f'<div style="display:flex;flex-direction:column;align-items:center"><div style="font-size:{fs}px;line-height:1;color:{c}">{big}</div><div style="font-size:24px;font-weight:700;color:#AEB4BA">{small}</div></div>'
scale = cell("6", "#FFFFFF", "vrsta") + f'<div style="display:flex;flex-direction:column;align-items:center"><div style="font-size:96px;line-height:1"><span style="color:#4C9BFF">2</span><span style="color:#AEB4BA;font-size:60px"> / </span><span style="color:#F0B429">3</span></div><div style="font-size:24px;font-weight:700;color:#AEB4BA">laka · srednja</div></div>' + cell("05", "#4CC38A", "rupa")
s2 = page(f'''
<div style="position:absolute;left:64px;top:168px;font-weight:900;font-size:76px;line-height:1;text-transform:uppercase">Kako se <span style="color:{RED}">čita?</span></div>
{board(scale, width=760, height=250, top=268, extra="display:flex;align-items:center;justify-content:center;gap:56px;font-weight:900")}
{mascot_small()}
<div style="position:absolute;left:64px;right:64px;top:556px;display:flex;flex-direction:column;gap:16px">
{item("6", "#1E2021", "#FFFFFF", "Kuglični radijalni ležaj", "Prva cifra kaže vrstu ležaja")}
{item("62", "#0057B8", "#FFFFFF", "Laka serija", "Tanji prstenovi, manji spoljni prečnik")}
{item("63", "#E0A100", "#1E2021", "Srednja serija", "Deblji prstenovi, veći spoljni prečnik i širina")}
{item("05", "#2E8B57", "#FFFFFF", "Unutrašnji prečnik (rupa)", "Od 04 naviše puta 5: 05 × 5 = 25 mm")}
</div>
<div style="position:absolute;left:64px;right:64px;top:968px;background:#F2F3F4;border:2px solid #DADDE0;border-radius:14px;padding:14px 28px;box-sizing:border-box">
<div style="font-weight:900;font-size:32px;color:{RED}">ISTI KRAJ OZNAKE</div>
<div style="font-weight:600;font-size:27px;color:#4A4F54;line-height:1.3">= ista rupa za osovinu. 6205 i 6305 – oba 25 mm.</div>
</div>
{next_hint("Pa u čemu je razlika?", bottom=140)}
''', 2, T)

s3 = page(f'''
<div style="position:absolute;left:64px;top:168px;font-weight:900;font-size:76px;line-height:1;text-transform:uppercase">6205 ili <span style="color:{RED}">6305?</span></div>
{board("""
<div style="font-weight:600;font-size:30px;color:#AEB4BA">d × D × B (mm):</div>
<div style="font-weight:900;font-size:60px;line-height:1.15;color:#4C9BFF">6205 = 25×52×15</div>
<div style="font-weight:900;font-size:60px;line-height:1.15;color:#F0B429">6305 = 25×62×17</div>
<div style="font-weight:600;font-size:26px;color:#AEB4BA;margin-top:6px">d rupa · D spolja · B širina</div>
""", width=760, height=320, top=268, extra="padding:0 0 0 44px;display:flex;flex-direction:column;justify-content:center")}
{mascot_small(top=350)}
<div style="position:absolute;left:64px;top:612px;font-weight:700;font-size:30px;color:#6B7075">63xx u odnosu na 62xx:</div>
<div style="position:absolute;left:64px;right:64px;top:662px;display:flex;flex-direction:column;gap:16px">
{item("1,6×", "#D5413A", "#FFFFFF", "Jači", "Nosivost C: 6205 = 14,8 kN, 6305 = 23,4 kN", chip_size=38)}
{item("+10", "#E0A100", "#1E2021", "Veći spolja", "Spoljni prečnik 62 mm umesto 52 mm")}
{item("+2", "#0057B8", "#FFFFFF", "Širi", "Širina 17 mm umesto 15 mm")}
</div>
<div style="position:absolute;left:64px;right:64px;top:968px;background:#F2F3F4;border:2px solid #DADDE0;border-radius:14px;padding:14px 28px;box-sizing:border-box">
<div style="font-weight:900;font-size:32px;color:{RED}">ZLATNO PRAVILO</div>
<div style="font-weight:600;font-size:27px;color:#4A4F54;line-height:1.3">Nisu zamenljivi: 6305 ne ulazi gde stoji 6205. Uzmi istu seriju.</div>
</div>
{next_hint("Gde da ga nađeš?", bottom=140)}
''', 3, T)

s4 = page(f'''
{tag("ŠKOLA LEŽAJEVA #7")}
{board("""
<div style="font-weight:600;font-size:40px;color:#AEB4BA">Ležajeve 62xx i 63xx nađi na:</div>
<div style="font-weight:900;font-size:128px;line-height:1.05;color:#D5413A">e-lager.rs</div>
""", extra="padding:0 0 0 52px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center")}
{mascot_big()}
<div style="position:absolute;left:64px;top:618px;font-weight:900;font-size:92px;line-height:0.95;text-transform:uppercase">Nisi<br><span style="color:{RED}">siguran?</span></div>
<div style="position:absolute;left:64px;top:806px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:830px;width:390px;font-weight:700;font-size:34px;line-height:1.25">Pošalji oznaku sa starog ležaja – mi nađemo pravi.</div>
{contact_buttons()}
<div style="position:absolute;left:64px;top:1138px;width:420px;font-weight:600;font-size:24px;color:#6B7075">Sačuvaj post – nova lekcija svake subote</div>
''', 4, T)

SLIDES = [s1, s2, s3, s4]
