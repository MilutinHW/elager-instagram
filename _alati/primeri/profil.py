from base import fonts, A, RED

# 1) Profilna slika (1080x1080) – ptica na crvenom krugu
def page(w, h, body, bg="#FFFFFF"):
    return f'''<!doctype html><html lang="sr"><head><meta charset="utf-8"><style>{fonts()}body{{margin:0}}</style></head><body>
<div style="position:relative;width:{w}px;height:{h}px;background:{bg};font-family:'Titillium Web',Arial,sans-serif;overflow:hidden">{body}</div></body></html>'''

profil = page(1080, 1080, f'''
<div style="position:absolute;left:40px;top:40px;width:1000px;height:1000px;border-radius:50%;background:radial-gradient(circle at 50% 40%,#E65A52 0%,{RED} 60%,#B8322C 100%)"></div>
<img src="{A}/maskota.png" style="position:absolute;left:-560px;top:80px;width:1560px;height:1572px;object-fit:contain">
''', bg="#FFFFFF")

ICONS = {
    "firme": '<path d="M3 21h18"/><path d="M5 21V10l5 3V10l5 3V6l4 2v13"/><path d="M8 17h2"/><path d="M13 17h2"/>',
    "kupovina": '<circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2 3h3l2.6 12.2a1.5 1.5 0 0 0 1.5 1.2h8.6a1.5 1.5 0 0 0 1.5-1.1L21 8H6.2"/>',
    "skola": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="5.5" r="1.3"/><circle cx="12" cy="18.5" r="1.3"/><circle cx="5.5" cy="12" r="1.3"/><circle cx="18.5" cy="12" r="1.3"/><circle cx="7.4" cy="7.4" r="1.3"/><circle cx="16.6" cy="16.6" r="1.3"/><circle cx="16.6" cy="7.4" r="1.3"/><circle cx="7.4" cy="16.6" r="1.3"/>',
    "isporuka": '<path d="M1 6h13v10H1z"/><path d="M14 9h4l3 3v4h-7"/><circle cx="5.5" cy="17.5" r="1.8"/><circle cx="17.5" cy="17.5" r="1.8"/>',
    "kontakt": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
}

def cover(key):
    svg = f'<svg width="420" height="420" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[key]}</svg>'
    return page(1080, 1920, f'''
<div style="position:absolute;left:0;top:0;right:0;bottom:0;background:radial-gradient(circle at 50% 50%,#E65A52 0%,{RED} 45%,#B8322C 100%)"></div>
<div style="position:absolute;left:240px;top:660px;width:600px;height:600px;border-radius:50%;border:10px solid rgba(255,255,255,0.35);display:flex;align-items:center;justify-content:center">{svg}</div>
''')

SLIDES = [profil] + [cover(k) for k in ["firme", "kupovina", "skola", "isporuka", "kontakt"]]
