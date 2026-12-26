from base import *

T = 4
RED = "#D5413A"

s1 = page(f'''
{tag("ŠKOLA LEŽAJEVA #9")}
{board(f"""
<div style="font-weight:600;font-size:36px;color:#AEB4BA">Ležaj ti opet otkazao?</div>
<div style="font-weight:900;font-size:112px;line-height:1.05;color:#F0B429">5 RAZLOGA</div>
<div style="font-weight:600;font-size:36px;color:#FFFFFF">i kako da ih izbegneš</div>
""", extra="padding:0 0 0 52px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center")}
<img src="{A}/maskota_misli.png" style="position:absolute;left:470px;top:560px;width:620px;height:620px;object-fit:contain">
<div style="position:absolute;left:64px;top:618px;font-weight:900;font-size:92px;line-height:0.95;text-transform:uppercase">Zašto<br>ležaj<br><span style="color:{RED}">otkaže?</span></div>
<div style="position:absolute;left:64px;top:910px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:932px;width:410px;font-weight:600;font-size:29px;line-height:1.3;color:#4A4F54">Većina otkaza ne dolazi od starosti, nego od greške koja se mogla izbeći.</div>
{swipe_btn(bottom=140)}
''', 1, T)

s2 = page(f'''
<div style="position:absolute;left:64px;top:168px;font-weight:900;font-size:76px;line-height:1;text-transform:uppercase">5 glavnih <span style="color:{RED}">uzroka</span></div>
{board("""
<div style="font-weight:600;font-size:30px;color:#AEB4BA">Ležaj ne otkaže sam od sebe.</div>
<div style="font-weight:900;font-size:54px;line-height:1.1;color:#FFFFFF">Najčešće ga <span style="color:#FF6B63">ubije greška.</span></div>
""", width=760, height=220, top=268, extra="padding:0 0 0 44px;display:flex;flex-direction:column;justify-content:center")}
<img src="{A}/maskota.png" style="position:absolute;left:812px;top:300px;width:240px;height:243px;object-fit:contain">
<div style="position:absolute;left:64px;right:64px;top:540px;display:flex;flex-direction:column;gap:16px">
{item("1", "#D5413A", "#FFFFFF", "Loše podmazivanje", "Premalo, previše, pogrešna ili stara mast")}
{item("2", "#E0A100", "#1E2021", "Prljavština i voda", "Prašina, opiljci i vlaga kroz oštećenu zaptivku")}
{item("3", "#0057B8", "#FFFFFF", "Pogrešna montaža", "Udarci čekićem, sila preneta preko kuglica")}
{item("4", "#2E8B57", "#FFFFFF", "Preopterećenje", "Prevelik teret ili pretesno naleganje na vratilu")}
{item("5", "#6A5ACD", "#FFFFFF", "Nije u osi", "Vratilo i kućište nisu poravnati, krivo vratilo")}
</div>
{next_hint("Šta kažu brojke?", bottom=140)}
''', 2, T)

def bar(label, pct, color):
    w = int(430 * pct / 36)
    return f'''<div style="display:flex;align-items:center;gap:18px;height:50px">
<div style="width:270px;font-weight:700;font-size:27px;color:#FFFFFF">{label}</div>
<div style="width:{w}px;height:34px;border-radius:8px;background:{color}"></div>
<div style="font-weight:900;font-size:34px;color:{color}">{pct}%</div></div>'''

bars = bar("Podmazivanje", 36, "#FF6B63") + bar("Zamor materijala", 34, "#F0B429") + bar("Montaža", 16, "#4C9BFF") + bar("Prljavština", 14, "#4CC38A")

s3 = page(f'''
<div style="position:absolute;left:64px;top:168px;font-weight:900;font-size:76px;line-height:1;text-transform:uppercase">Šta kaže <span style="color:{RED}">SKF?</span></div>
{board(f"""
<div style="font-weight:600;font-size:28px;color:#AEB4BA;margin-bottom:10px">Uzroci otkaza ležaja:</div>
{bars}
""", width=952, height=360, top=268, extra="padding:0 0 0 40px;display:flex;flex-direction:column;justify-content:center;gap:6px")}
<div style="position:absolute;left:64px;right:64px;top:660px;font-weight:900;font-size:44px;line-height:1.15">Čak <span style="color:{RED}">1 od 3</span> ležaja otkaže zbog podmazivanja.</div>
<div style="position:absolute;left:64px;right:64px;top:728px;font-weight:600;font-size:25px;line-height:1.3;color:#6B7075">Zamor je kraj radnog veka – preopterećenje i krivo vratilo ga ubrzavaju.</div>
<div style="position:absolute;left:64px;right:64px;top:812px;background:#F2F3F4;border:2px solid #DADDE0;border-radius:14px;padding:16px 28px;box-sizing:border-box">
<div style="font-weight:900;font-size:32px;color:{RED}">SAVET MAJSTORA</div>
<div style="font-weight:600;font-size:26px;color:#4A4F54;line-height:1.3">Podmaži na vreme, pravom mašću i u pravoj količini – previše masti greje ležaj kao i premalo. Ležaj se nabija preko prstena koji naleže, nikad čekićem preko kuglica.</div>
</div>
{next_hint("Gde da nađeš novi?", bottom=140)}
''', 3, T)

s4 = page(f'''
{tag("ŠKOLA LEŽAJEVA #9")}
{board("""
<div style="font-weight:600;font-size:40px;color:#AEB4BA">Treba ti novi ležaj? Nađi ga na:</div>
<div style="font-weight:900;font-size:128px;line-height:1.05;color:#D5413A">e-lager.rs</div>
""", extra="padding:0 0 0 52px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center")}
<img src="{A}/maskota_kljuc.png" style="position:absolute;left:470px;top:560px;width:620px;height:620px;object-fit:contain">
<div style="position:absolute;left:64px;top:618px;font-weight:900;font-size:92px;line-height:0.95;text-transform:uppercase">Ne znaš<br><span style="color:{RED}">oznaku?</span></div>
<div style="position:absolute;left:64px;top:806px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:830px;width:390px;font-weight:700;font-size:34px;line-height:1.25">Pošalji sliku ležaja – mi ga nađemo.</div>
{contact_buttons()}
<div style="position:absolute;left:64px;top:1138px;width:420px;font-weight:600;font-size:24px;color:#6B7075">Sačuvaj post – nova lekcija svake subote</div>
''', 4, T)

SLIDES = [s1, s2, s3, s4]
