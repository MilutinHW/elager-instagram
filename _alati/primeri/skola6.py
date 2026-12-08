from base import *

T = 4
RED = "#D5413A"

s1 = page(f'''
{tag("ŠKOLA LEŽAJEVA #6")}
{board(f"""
<div style="font-weight:600;font-size:36px;color:#AEB4BA">Ista mera, druga oznaka:</div>
<div style="font-weight:900;font-size:112px;line-height:1.05;color:#FFFFFF">6205-2RS <span style="color:#F0B429">C3</span></div>
""", extra="padding:0 0 0 52px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center")}
{mascot_big()}
<div style="position:absolute;left:64px;top:618px;font-weight:900;font-size:92px;line-height:0.95;text-transform:uppercase">C3 ili<br>CN –<br><span style="color:{RED}">koji ti<br>treba?</span></div>
<div style="position:absolute;left:64px;top:984px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:1006px;width:400px;font-weight:600;font-size:30px;line-height:1.3;color:#4A4F54">Dva slova koja određuju zazor u ležaju.</div>
{swipe_btn(bottom=140)}
''', 1, T)

scale = "".join(
    f'<div style="display:flex;flex-direction:column;align-items:center"><div style="font-size:{fs}px;line-height:1;color:{c}">{l}</div><div style="font-size:24px;font-weight:700;color:#AEB4BA">{s}</div></div>'
    for l, c, s, fs in [("C2", "#A99BFF", "manji", 70), ("CN", "#4CC38A", "normalan", 86), ("C3", "#F0B429", "veći", 86), ("C4", "#FF6B63", "još veći", 70)]
)
s2 = page(f'''
<div style="position:absolute;left:64px;top:168px;font-weight:900;font-size:76px;line-height:1;text-transform:uppercase">Šta je <span style="color:{RED}">zazor?</span></div>
{board(f'<div style="font-size:30px;font-weight:700;color:#AEB4BA;position:absolute;top:26px;left:40px">od manjeg ka većem zazoru →</div>{scale}', width=760, height=290, top=268, extra="display:flex;align-items:flex-end;justify-content:center;gap:52px;padding-bottom:30px;font-weight:900;position:absolute")}
{mascot_small()}
<div style="position:absolute;left:64px;right:64px;top:600px;display:flex;flex-direction:column;gap:18px">
{item("↔", "#1E2021", "#FFFFFF", "Zazor", "Koliko unutrašnji prsten može da se pomeri u odnosu na spoljni")}
{item("CN", "#2E8B57", "#FFFFFF", "Normalan zazor", "Na ležaju NE piše ništa – 6205-2RS je već CN")}
{item("C3", "#E0A100", "#1E2021", "Veći od normalnog", "Najčešći kod elektromotora i ležajeva koji se greju")}
{item("C4", "#D5413A", "#FFFFFF", "Još veći", "Teški uslovi: vibraciona sita, sušare, velika toplota")}
</div>
{next_hint("Kada uzeti C3?", bottom=140)}
''', 2, T)

s3 = page(f'''
<div style="position:absolute;left:64px;top:168px;font-weight:900;font-size:76px;line-height:1;text-transform:uppercase">Kada <span style="color:{RED}">C3?</span></div>
{board("""
<div style="font-weight:600;font-size:32px;color:#AEB4BA">Zazor kod 6205 (otvor 25 mm):</div>
<div style="display:flex;gap:56px;margin-top:6px">
<div><div style="font-weight:900;font-size:64px;line-height:1.05;color:#4CC38A">CN</div><div style="font-weight:700;font-size:38px;color:#FFFFFF">5–20 µm</div></div>
<div><div style="font-weight:900;font-size:64px;line-height:1.05;color:#F0B429">C3</div><div style="font-weight:700;font-size:38px;color:#FFFFFF">13–28 µm</div></div>
</div>
<div style="font-weight:600;font-size:26px;color:#AEB4BA;margin-top:8px">1 µm = 0,001 mm – tanje od vlasi kose</div>
""", width=760, height=330, top=268, extra="padding:0 0 0 44px;display:flex;flex-direction:column;justify-content:center")}
{mascot_small(top=350)}
<div style="position:absolute;left:64px;right:64px;top:630px;display:flex;flex-direction:column;gap:18px">
{item("1", "#E0A100", "#1E2021", "Elektromotori", "Unutrašnji prsten se greje više od spoljnog i širi se")}
{item("2", "#0057B8", "#FFFFFF", "Čvrsto naleganje", "Ležaj nabijen na vratilo i u kućište gubi deo zazora")}
{item("3", "#2E8B57", "#FFFFFF", "Toplota i brzina", "Što je toplije i brže, treba više prostora")}
</div>
<div style="position:absolute;left:64px;right:64px;top:958px;background:#F2F3F4;border:2px solid #DADDE0;border-radius:14px;padding:16px 28px;box-sizing:border-box">
<div style="font-weight:900;font-size:32px;color:{RED}">MENJAŠ LEŽAJ?</div>
<div style="font-weight:600;font-size:27px;color:#4A4F54;line-height:1.3">Uzmi isti zazor koji piše na starom. Nema oznake → CN.</div>
</div>
{next_hint("Gde da ih nađeš?", bottom=140)}
''', 3, T)

s4 = page(f'''
{tag("ŠKOLA LEŽAJEVA #6")}
{board("""
<div style="font-weight:600;font-size:40px;color:#AEB4BA">C3 i CN ležajevi na stanju:</div>
<div style="font-weight:900;font-size:128px;line-height:1.05;color:#D5413A">e-lager.rs</div>
""", extra="padding:0 0 0 52px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center")}
{mascot_big()}
<div style="position:absolute;left:64px;top:618px;font-weight:900;font-size:92px;line-height:0.95;text-transform:uppercase">Nisi<br><span style="color:{RED}">siguran?</span></div>
<div style="position:absolute;left:64px;top:806px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:830px;width:390px;font-weight:700;font-size:34px;line-height:1.25">Pošalji sliku starog ležaja – mi ti kažemo koji treba.</div>
{contact_buttons()}
<div style="position:absolute;left:64px;top:1138px;width:420px;font-weight:600;font-size:24px;color:#6B7075">Sačuvaj post – nova lekcija svake subote</div>
''', 4, T)

SLIDES = [s1, s2, s3, s4]
