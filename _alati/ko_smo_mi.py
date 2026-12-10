from base import *

T = 4

s1 = page(f'''
{tag("UPOZNAJTE NAS")}
{board(f"""
<div style="font-weight:600;font-size:36px;color:#AEB4BA">HANDLER WEST doo · Beograd</div>
<div style="font-weight:900;font-size:80px;line-height:1.08;color:#FFFFFF">e-lager<span style="color:#F0B429">.rs</span></div>
<div style="font-weight:700;font-size:34px;color:#AEB4BA">ležajevi i delovi za održavanje</div>
""", extra="padding:0 0 0 52px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center")}
{mascot_big()}
<div style="position:absolute;left:64px;top:618px;font-weight:900;font-size:96px;line-height:0.95;text-transform:uppercase">Ko smo<br><span style="color:{RED}">mi?</span></div>
<div style="position:absolute;left:64px;top:820px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:844px;width:400px;font-weight:600;font-size:30px;line-height:1.3;color:#4A4F54">Od 2018. snabdevamo fabrike, servise, radionice i poljoprivredna gazdinstva.</div>
{swipe_btn(bottom=140)}
''', 1, T)

def stat(num, label, color):
    return f'<div style="background:#F2F3F4;border:2px solid #DADDE0;border-radius:18px;padding:26px 30px;box-sizing:border-box"><div style="font-weight:900;font-size:84px;line-height:1;color:{color}">{num}</div><div style="font-weight:700;font-size:30px;color:#4A4F54;text-transform:uppercase;margin-top:8px">{label}</div></div>'

s2 = page(f'''
<div style="position:absolute;left:64px;top:168px;font-weight:900;font-size:76px;line-height:1;text-transform:uppercase">Naše <span style="color:{RED}">brojke</span></div>
{mascot_small(left=812, top=150)}
<div style="position:absolute;left:64px;right:64px;top:400px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
{stat("2018.", "godina osnivanja", RED)}
{stat("3.000+", "kupaca", "#1E2021")}
{stat("40.000+", "proizvoda", "#1E2021")}
{stat("1–3", "radna dana isporuka", RED)}
</div>
<div style="position:absolute;left:64px;right:64px;top:870px;background:#1E2021;border:12px solid #9AA0A6;border-radius:22px;padding:28px 40px;box-sizing:border-box">
<div style="font-weight:900;font-size:44px;line-height:1.15;color:#FFFFFF">Distributer svih <span style="color:#F0B429">najvećih brendova</span></div>
<div style="font-weight:600;font-size:28px;color:#AEB4BA;margin-top:6px">ležajevi · zaptivanje · lepkovi · prenos snage</div>
</div>
{next_hint("Šta sve imamo?", bottom=140)}
''', 2, T)

s3 = page(f'''
<div style="position:absolute;left:64px;top:168px;font-weight:900;font-size:76px;line-height:1;text-transform:uppercase">Šta <span style="color:{RED}">nudimo</span></div>
{mascot_small(left=812, top=150)}
<div style="position:absolute;left:64px;right:64px;top:330px;display:flex;flex-direction:column;gap:22px">
{item("L", "#D5413A", "#FFFFFF", "Ležajevi", "Kuglični, valjkasti, konusni, igličasti, buričasti…")}
{item("K", "#0057B8", "#FFFFFF", "Kućišta i ležajne jedinice", "UCP, UCF, UCFL, SN kućišta i insert ležajevi")}
{item("S", "#E0A100", "#1E2021", "Semerinzi i zaptivke", "NBR i Viton (FKM), veliki izbor mera")}
{item("P", "#2E8B57", "#FFFFFF", "Prenos snage", "Kaiševi, lanci, lančanici, remenice")}
{item("T", "#645CA7", "#FFFFFF", "Lepkovi i masti", "LOCTITE lepkovi i masti za ležajeve")}
</div>
<div style="position:absolute;left:64px;right:64px;top:930px;background:#F2F3F4;border:2px solid #DADDE0;border-radius:14px;padding:16px 28px;box-sizing:border-box">
<div style="font-weight:900;font-size:32px;color:{RED}">NE ZNATE OZNAKU?</div>
<div style="font-weight:600;font-size:27px;color:#4A4F54;line-height:1.3">Pošaljite mere ili sliku dela – pomažemo oko zamene.</div>
</div>
{next_hint("Kako da poručite?", bottom=140)}
''', 3, T)

s4 = page(f'''
{tag("UPOZNAJTE NAS")}
{board("""
<div style="font-weight:600;font-size:40px;color:#AEB4BA">Poručite online ili nas pozovite:</div>
<div style="font-weight:900;font-size:110px;line-height:1.05;color:#FFFFFF">066 574 4628</div>
""", extra="padding:0 0 0 52px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center")}
{mascot_big()}
<div style="position:absolute;left:64px;top:618px;font-weight:900;font-size:84px;line-height:0.95;text-transform:uppercase">Brzo<br><span style="color:{RED}">do dela</span></div>
<div style="position:absolute;left:64px;top:800px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:824px;width:400px;font-weight:700;font-size:32px;line-height:1.25">Brza pošta na vašu adresu, širom Srbije.</div>
{contact_buttons()}
<div style="position:absolute;left:64px;top:1138px;width:420px;font-weight:600;font-size:24px;color:#6B7075">Online porudžbine: www.e-lager.rs</div>
''', 4, T)

SLIDES = [s1, s2, s3, s4]
