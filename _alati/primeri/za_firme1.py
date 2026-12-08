from base import *

T = 4

s1 = page(f'''
{tag("ZA FIRME")}
{board(f"""
<div style="font-weight:600;font-size:36px;color:#AEB4BA">Jedan dobavljač za održavanje:</div>
<div style="font-weight:900;font-size:76px;line-height:1.08;color:#FFFFFF">ležajevi · kućišta<br><span style="color:#F0B429">semerinzi · LOCTITE</span></div>
""", extra="padding:0 0 0 52px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center")}
{mascot_big()}
<div style="position:absolute;left:64px;top:618px;font-weight:900;font-size:84px;line-height:0.95;text-transform:uppercase">Nabavka<br>za vašu<br><span style="color:{RED}">firmu?</span></div>
<div style="position:absolute;left:64px;top:900px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:922px;width:400px;font-weight:600;font-size:30px;line-height:1.3;color:#4A4F54">Fabrike, servisi, radionice i poljoprivredna gazdinstva.</div>
{swipe_btn(bottom=140)}
''', 1, T)

s2 = page(f'''
<div style="position:absolute;left:64px;top:168px;font-weight:900;font-size:76px;line-height:1;text-transform:uppercase">Šta <span style="color:{RED}">dobijate</span></div>
{board("""
<div style="font-weight:900;font-size:110px;line-height:1;color:#FFFFFF">30.000<span style="color:#F0B429">+</span></div>
<div style="font-weight:700;font-size:34px;color:#AEB4BA">proizvoda za održavanje</div>
""", width=760, height=290, top=268, extra="padding:0 0 0 48px;display:flex;flex-direction:column;justify-content:center")}
{mascot_small()}
<div style="position:absolute;left:64px;right:64px;top:596px;display:flex;flex-direction:column;gap:16px">
{item("✓", "#2E8B57", "#FFFFFF", "Distributer", "Svih najvećih brendova – ležajevi, lepkovi, zaptivke")}
{item("€", "#0057B8", "#FFFFFF", "Ponuda po vašem spisku", "Pošaljete spisak – dobijete cene i rok isporuke")}
{item("R", "#E0A100", "#1E2021", "Plaćanje po predračunu", "Račun na firmu, sva dokumentacija uredna")}
{item("?", "#645CA7", "#FFFFFF", "Pomoć oko zamene", "Nema oznake ili je stari brend? Nađemo ekvivalent")}
</div>
{next_hint("Kako ide saradnja?", bottom=140)}
''', 2, T)

s3 = page(f'''
<div style="position:absolute;left:64px;top:168px;font-weight:900;font-size:76px;line-height:1;text-transform:uppercase">Tri <span style="color:{RED}">koraka</span></div>
{board("""
<div style="display:flex;align-items:center;gap:18px;font-weight:900;font-size:50px;color:#FFFFFF">
<span style="color:#F0B429">Spisak</span><span style="color:#6B7075">→</span><span style="color:#4C9BFF">Ponuda</span><span style="color:#6B7075">→</span><span style="color:#4CC38A">Isporuka</span></div>
""", width=760, height=250, top=268, extra="display:flex;align-items:center;justify-content:center")}
{mascot_small(top=300)}
<div style="position:absolute;left:64px;right:64px;top:570px;display:flex;flex-direction:column;gap:18px">
{item("1", "#E0A100", "#1E2021", "Pošaljite spisak", "Oznake, mere ili sliku dela – Viberom ili pozivom")}
{item("2", "#0057B8", "#FFFFFF", "Dobijete ponudu", "Sa cenama, stanjem na lageru i rokom isporuke")}
{item("3", "#2E8B57", "#FFFFFF", "Isporuka na adresu", "Brzo i sigurno, bilo gde u Srbiji")}
</div>
<div style="position:absolute;left:64px;right:64px;top:906px;background:#F2F3F4;border:2px solid #DADDE0;border-radius:14px;padding:16px 28px;box-sizing:border-box">
<div style="font-weight:900;font-size:32px;color:{RED}">REDOVNA NABAVKA?</div>
<div style="font-weight:600;font-size:27px;color:#4A4F54;line-height:1.3">Za firme koje kupuju stalno dogovaramo posebne uslove – pitajte nas.</div>
</div>
{next_hint("Javite nam se", bottom=140)}
''', 3, T)

s4 = page(f'''
{tag("ZA FIRME")}
{board("""
<div style="font-weight:600;font-size:40px;color:#AEB4BA">Pošaljite spisak za ponudu:</div>
<div style="font-weight:900;font-size:110px;line-height:1.05;color:#FFFFFF">066 574 4628</div>
""", extra="padding:0 0 0 52px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center")}
{mascot_big()}
<div style="position:absolute;left:64px;top:618px;font-weight:900;font-size:84px;line-height:0.95;text-transform:uppercase">Postanite<br><span style="color:{RED}">partner</span></div>
<div style="position:absolute;left:64px;top:800px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:824px;width:400px;font-weight:700;font-size:32px;line-height:1.25">Jedan kontakt za sve delove za održavanje.</div>
{contact_buttons()}
<div style="position:absolute;left:64px;top:1138px;width:420px;font-weight:600;font-size:24px;color:#6B7075">Online porudžbine: www.e-lager.rs</div>
''', 4, T)

SLIDES = [s1, s2, s3, s4]
