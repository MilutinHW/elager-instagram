import random
from base import A, fonts, RED

def confetti(w, h, n, seed=7, avoid=None):
    r = random.Random(seed); out = []
    cols = ["#D5413A", "#F0B429", "#4C9BFF", "#FFFFFF", "#4CC38A"]
    for _ in range(n):
        x, y = r.randint(0, w), r.randint(0, h)
        if avoid and avoid[0] < x < avoid[2] and avoid[1] < y < avoid[3]:
            continue
        c = r.choice(cols); rot = r.randint(0, 180); op = r.uniform(0.55, 0.95)
        if r.random() < 0.6:
            out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{r.randint(8,16)}px;height:{r.randint(16,30)}px;background:{c};opacity:{op:.2f};transform:rotate({rot}deg);border-radius:3px"></div>')
        else:
            s = r.randint(8, 14)
            out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{c};opacity:{op:.2f};border-radius:50%"></div>')
    return "".join(out)

def flake(x, y, s, op):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;opacity:{op}" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round"><path d="M12 2v20M2 12h20M4.9 4.9l14.2 14.2M19.1 4.9L4.9 19.1M12 2l-2 2.5M12 2l2 2.5M12 22l-2-2.5M12 22l2-2.5M2 12l2.5-2M2 12l2.5 2M22 12l-2.5-2M22 12l-2.5 2"/></svg>'

def ball(x, length, r, color, light, seed=0):
    return f'''<svg style="position:absolute;left:{x-r-4}px;top:0" width="{2*r+8}" height="{length+2*r+20}" viewBox="0 0 {2*r+8} {length+2*r+20}">
<defs><radialGradient id="g{seed}" cx="0.35" cy="0.3" r="0.75"><stop offset="0" stop-color="{light}"/><stop offset="0.45" stop-color="{color}"/><stop offset="1" stop-color="#000000" stop-opacity="0.85"/></radialGradient>
<linearGradient id="c{seed}" x1="0" x2="1"><stop offset="0" stop-color="#8A6A1E"/><stop offset="0.5" stop-color="#F6D77A"/><stop offset="1" stop-color="#8A6A1E"/></linearGradient></defs>
<line x1="{r+4}" y1="0" x2="{r+4}" y2="{length}" stroke="#C9A646" stroke-width="2"/>
<rect x="{r+4-r*0.28}" y="{length}" width="{r*0.56}" height="{r*0.34}" rx="3" fill="url(#c{seed})"/>
<circle cx="{r+4}" cy="{length+r*0.34+r-2}" r="{r}" fill="url(#g{seed})"/>
<ellipse cx="{r+4-r*0.35}" cy="{length+r*0.34+r*0.6}" rx="{r*0.22}" ry="{r*0.13}" fill="#FFFFFF" opacity="0.55" transform="rotate(-35 {r+4-r*0.35} {length+r*0.34+r*0.6})"/>
</svg>'''

def sparkle(x, y, s, op=0.9):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;opacity:{op}" width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 0 L14 10 L24 12 L14 14 L12 24 L10 14 L0 12 L10 10 Z" fill="#F6D77A"/></svg>'

def snow(w, h, n, seed=2):
    r = random.Random(seed)
    return "".join(f'<div style="position:absolute;left:{r.randint(0,w)}px;top:{r.randint(0,h)}px;width:{(s:=r.randint(3,8))}px;height:{s}px;border-radius:50%;background:#FFFFFF;opacity:{r.uniform(0.25,0.7):.2f}"></div>' for _ in range(n))

def doc(w, h, body):
    return f'''<!doctype html><html lang="sr"><head><meta charset="utf-8"><style>{fonts()}body{{margin:0}}</style></head><body>
<div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;font-family:'Titillium Web',Arial,sans-serif;color:#FFFFFF;background:radial-gradient(circle at 70% 40%,#2c3033 0%,#1E2021 55%,#141516 100%)">
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,0.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,0.035) 1px,transparent 1px);background-size:40px 40px"></div>
{body}</div></body></html>'''

# Email zaglavlje 1200 x 720
W, H = 1200, 720
mail = doc(W, H, f'''
{snow(W, H, 90, seed=3)}{ball(700, 40, 30, '#D5413A', '#FF8A80', 1)}{ball(800, 95, 40, '#F0B429', '#FFE7A3', 2)}{ball(905, 30, 26, '#2F6FD6', '#9CC3FF', 3)}{ball(1010, 8, 24, '#D5413A', '#FF8A80', 4)}{ball(1120, 20, 28, '#F0B429', '#FFE7A3', 5)}{sparkle(560, 150, 34)}{sparkle(1140, 300, 26, 0.7)}{sparkle(470, 520, 22, 0.6)}{sparkle(590, 60, 18, 0.6)}
<div style="position:absolute;left:52px;top:34px;background:#FFFFFF;border-radius:14px;padding:12px 18px"><img src="{A}/logo.png" style="display:block;width:340px;height:58px;object-fit:contain"></div>
<div style="position:absolute;left:64px;top:134px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:170px;font-weight:700;font-size:40px;color:#AEB4BA;letter-spacing:2px">SREĆNA</div>
<div style="position:absolute;left:60px;top:206px;font-weight:900;font-size:150px;line-height:1;text-transform:uppercase">NOVA</div>
<div style="position:absolute;left:60px;top:346px;font-weight:900;font-size:190px;line-height:1;color:#F0B429;text-shadow:0 8px 30px rgba(240,180,41,0.35)">2027.</div>
<div style="position:absolute;left:66px;top:566px;font-weight:600;font-size:34px;color:#FFFFFF">Hvala na saradnji u 2026!</div>
<div style="position:absolute;left:66px;top:616px;font-weight:700;font-size:26px;color:#D5413A">www.e-lager.rs</div>
<img src="{A}/maskota.png" style="position:absolute;left:640px;top:110px;width:540px;height:548px;object-fit:contain;filter:drop-shadow(0 20px 30px rgba(0,0,0,0.45))">
''')

# Instagram 1080 x 1350
W2, H2 = 1080, 1350
ig = doc(W2, H2, f'''
{snow(W2, H2, 120, seed=11)}{ball(640, 30, 30, '#2F6FD6', '#9CC3FF', 1)}{ball(760, 120, 44, '#D5413A', '#FF8A80', 2)}{ball(880, 50, 32, '#F0B429', '#FFE7A3', 3)}{ball(990, 160, 40, '#D5413A', '#FF8A80', 4)}{ball(1050, 20, 24, '#F0B429', '#FFE7A3', 5)}{sparkle(720, 420, 34)}{sparkle(980, 470, 26, 0.7)}{sparkle(600, 250, 20, 0.6)}{sparkle(470, 1100, 24, 0.6)}
<div style="position:absolute;left:52px;top:40px;background:#FFFFFF;border-radius:16px;padding:14px 22px"><img src="{A}/logo.png" style="display:block;width:400px;height:69px;object-fit:contain"></div>
<div style="position:absolute;left:64px;top:160px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:210px;font-weight:700;font-size:52px;color:#AEB4BA;letter-spacing:3px">SREĆNA</div>
<div style="position:absolute;left:58px;top:256px;font-weight:900;font-size:190px;line-height:1">NOVA</div>
<div style="position:absolute;left:58px;top:430px;font-weight:900;font-size:240px;line-height:1;color:#F0B429;text-shadow:0 10px 40px rgba(240,180,41,0.35)">2027.</div>
<div style="position:absolute;left:66px;top:740px;width:420px;font-weight:700;font-size:40px;line-height:1.25">Hvala svim kupcima na poverenju u 2026!</div>
<div style="position:absolute;left:66px;top:900px;width:390px;font-weight:600;font-size:30px;line-height:1.3;color:#AEB4BA">Zdravu i uspešnu godinu – i mašine koje rade bez zastoja.</div>
<img src="{A}/maskota.png" style="position:absolute;left:540px;top:700px;width:520px;height:527px;object-fit:contain;filter:drop-shadow(0 20px 30px rgba(0,0,0,0.45))">
<div style="position:absolute;left:0;right:0;bottom:0;height:110px;background:#161616;border-top:3px solid {RED};display:flex;align-items:center;justify-content:space-between;padding:0 64px;box-sizing:border-box"><div style="font-weight:700;font-size:26px;color:#9AA0A6">HANDLER WEST</div><div style="font-weight:700;font-size:30px">www.e-lager.rs</div></div>
''')
