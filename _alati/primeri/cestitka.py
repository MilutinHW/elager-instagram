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

def doc(w, h, body):
    return f'''<!doctype html><html lang="sr"><head><meta charset="utf-8"><style>{fonts()}body{{margin:0}}</style></head><body>
<div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;font-family:'Titillium Web',Arial,sans-serif;color:#FFFFFF;background:radial-gradient(circle at 70% 40%,#2c3033 0%,#1E2021 55%,#141516 100%)">
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,0.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,0.035) 1px,transparent 1px);background-size:40px 40px"></div>
{body}</div></body></html>'''

# Email zaglavlje 1200 x 720
W, H = 1200, 720
mail = doc(W, H, f'''
{confetti(W, H, 120, seed=3, avoid=(30, 20, 660, 700))}
{flake(560, 70, 46, 0.35)}{flake(1100, 600, 38, 0.3)}{flake(80, 600, 30, 0.25)}
<div style="position:absolute;left:52px;top:34px;background:#FFFFFF;border-radius:14px;padding:12px 18px"><img src="{A}/logo.png" style="display:block;width:340px;height:58px;object-fit:contain"></div>
<div style="position:absolute;left:64px;top:134px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:170px;font-weight:700;font-size:40px;color:#AEB4BA;letter-spacing:2px">SREĆNA</div>
<div style="position:absolute;left:60px;top:206px;font-weight:900;font-size:150px;line-height:1;text-transform:uppercase">NOVA</div>
<div style="position:absolute;left:60px;top:346px;font-weight:900;font-size:190px;line-height:1;color:#F0B429;text-shadow:0 8px 30px rgba(240,180,41,0.35)">2027.</div>
<div style="position:absolute;left:66px;top:566px;font-weight:600;font-size:34px;color:#FFFFFF">Hvala na saradnji u 2026!</div>
<div style="position:absolute;left:66px;top:616px;font-weight:700;font-size:26px;color:#D5413A">www.e-lager.rs</div>
<img src="{A}/maskota_deda.png" style="position:absolute;left:575px;top:-6px;width:640px;height:640px;object-fit:contain;filter:drop-shadow(0 20px 30px rgba(0,0,0,0.45))">
''')

# Instagram 1080 x 1350
W2, H2 = 1080, 1350
ig = doc(W2, H2, f'''
{confetti(W2, H2, 170, seed=11, avoid=(30, 20, 700, 1030))}
{flake(860, 170, 50, 0.35)}{flake(960, 330, 34, 0.3)}{flake(70, 1150, 34, 0.25)}
<div style="position:absolute;left:52px;top:40px;background:#FFFFFF;border-radius:16px;padding:14px 22px"><img src="{A}/logo.png" style="display:block;width:400px;height:69px;object-fit:contain"></div>
<div style="position:absolute;left:64px;top:160px;width:120px;height:6px;background:{RED}"></div>
<div style="position:absolute;left:64px;top:210px;font-weight:700;font-size:52px;color:#AEB4BA;letter-spacing:3px">SREĆNA</div>
<div style="position:absolute;left:58px;top:256px;font-weight:900;font-size:190px;line-height:1">NOVA</div>
<div style="position:absolute;left:58px;top:430px;font-weight:900;font-size:240px;line-height:1;color:#F0B429;text-shadow:0 10px 40px rgba(240,180,41,0.35)">2027.</div>
<div style="position:absolute;left:66px;top:740px;width:420px;font-weight:700;font-size:40px;line-height:1.25">Hvala svim kupcima na poverenju u 2026!</div>
<div style="position:absolute;left:66px;top:900px;width:390px;font-weight:600;font-size:30px;line-height:1.3;color:#AEB4BA">Zdravu i uspešnu godinu – i mašine koje rade bez zastoja.</div>
<img src="{A}/maskota_deda.png" style="position:absolute;left:452px;top:600px;width:640px;height:640px;object-fit:contain;filter:drop-shadow(0 20px 30px rgba(0,0,0,0.45))">
<div style="position:absolute;left:0;right:0;bottom:0;height:110px;background:#161616;border-top:3px solid {RED};display:flex;align-items:center;justify-content:space-between;padding:0 64px;box-sizing:border-box"><div style="font-weight:700;font-size:26px;color:#9AA0A6">HANDLER WEST</div><div style="font-weight:700;font-size:30px">www.e-lager.rs</div></div>
''')
