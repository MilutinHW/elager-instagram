"""Reel „Kako radi LOCTITE 243“ – verzija 2 (efekti, prelazi, lupa sa presekom navoja). 1080x1920, 30 fps.
python3 reel_loctite2.py <izlazni_folder> [probe]"""
import sys, os, subprocess, asyncio, shutil
from base import fonts, A, RED, VIBER, PHONE
from playwright.async_api import async_playwright

W, H, FPS = 1080, 1920, 30
SCENES = [("intro", 3.0), ("problem", 3.8), ("ocisti", 3.8), ("nanesi", 3.6), ("zavrni", 3.4), ("lupa", 4.6), ("cekaj", 3.6), ("rezultat", 4.2), ("kraj", 4.0)]
DUR = dict(SCENES)

HTML = f'''<!doctype html><html lang="sr"><head><meta charset="utf-8"><style>{fonts()}
body{{margin:0}} #r{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#FFFFFF;color:#1E2021;font-family:'Titillium Web',Arial,sans-serif}}
#bg{{position:absolute;left:-80px;top:-80px;width:1240px;height:2080px;background-image:linear-gradient(rgba(30,32,33,0.055) 1px,transparent 1px),linear-gradient(90deg,rgba(30,32,33,0.055) 1px,transparent 1px);background-size:40px 40px}}
#vg{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 52%,rgba(255,255,255,0) 52%,rgba(30,32,33,0.16) 100%);pointer-events:none}}
.abs{{position:absolute}}
.cap{{position:absolute;left:64px;right:64px;top:1490px;background:#1E2021;border-left:10px solid {RED};border-radius:22px;padding:26px 34px;box-sizing:border-box;font-weight:600;font-size:40px;line-height:1.28;color:#FFFFFF;box-shadow:0 16px 36px rgba(0,0,0,0.28)}}
.cap b{{color:#F0B429;font-weight:900}}
.tag{{position:absolute;left:64px;top:262px;background:{RED};color:#FFFFFF;border-radius:999px;padding:8px 30px;font-weight:700;font-size:34px;letter-spacing:1px;box-shadow:0 8px 18px rgba(213,65,58,0.35)}}
.ttl{{position:absolute;left:64px;top:346px;font-weight:900;font-size:96px;line-height:1;text-transform:uppercase;white-space:nowrap}}
.chip{{background:#FFFFFF;border:2px solid #DADDE0;border-radius:16px;padding:10px 24px;font-weight:700;font-size:36px;box-shadow:0 8px 18px rgba(0,0,0,0.10)}}
</style></head><body><div id="r">
<div id="bg"></div>
<div id="rays" class="abs" style="display:none"></div>
<img src="{A}/logo.png" class="abs" style="left:64px;top:110px;width:460px;height:79px;object-fit:contain;object-position:left center">
<div class="abs" style="left:0;right:0;top:216px;height:3px;background:{RED}"></div>
<div id="c"></div>
<img id="m" src="{A}/maskota.png" class="abs" style="display:none">
<img id="p1" src="{A}/proizvodi/loctite243.png" class="abs" style="display:none">
<img id="p2" src="{A}/proizvodi/loctite7063.png" class="abs" style="display:none">
<div id="top"></div>
<div id="vg"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:150px;background:#161616;border-top:3px solid {RED};display:flex;align-items:center;justify-content:center;font-weight:700;font-size:40px;color:#FFFFFF">www.e-lager.rs</div>
<div id="wipe"></div>
</div>
<script>
const RED="{RED}", VIBER=`{VIBER}`, PHONE=`{PHONE}`, DUR={dict(SCENES)!r};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ez=x=>{{x=cl(x);return x*x*(3-2*x)}};
const eo=x=>{{x=cl(x);return 1-Math.pow(1-x,3)}};
const eb=x=>{{x=cl(x);return 1+2.70158*Math.pow(x-1,3)+1.70158*Math.pow(x-1,2)}};
const rnd=i=>{{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)}};
const inn=(t,d=0,dur=0.4)=>{{const k=eo((t-d)/dur);return `opacity:${{cl((t-d)/(dur*0.6))}};transform:translateY(${{(1-k)*40}}px)`}};
const pop=(t,d=0,dur=0.45)=>`opacity:${{cl((t-d)/0.12)}};transform:scale(${{t<d?0:eb((t-d)/dur)}})`;
const $=id=>document.getElementById(id);

const DEFS=`<defs>
<linearGradient id="gSteel" x1="0" x2="1"><stop offset="0" stop-color="#8B939B"/><stop offset="0.22" stop-color="#F2F4F6"/><stop offset="0.5" stop-color="#BFC6CC"/><stop offset="0.82" stop-color="#8A929A"/><stop offset="1" stop-color="#5F676F"/></linearGradient>
<linearGradient id="gPlate" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#8A9097"/><stop offset="0.25" stop-color="#6B7075"/><stop offset="1" stop-color="#3E4246"/></linearGradient>
<linearGradient id="gHead" x1="0" x2="1"><stop offset="0" stop-color="#6F767D"/><stop offset="0.35" stop-color="#C9CED3"/><stop offset="0.65" stop-color="#9AA1A8"/><stop offset="1" stop-color="#565C62"/></linearGradient>
<linearGradient id="gGlue" x1="0" x2="1"><stop offset="0" stop-color="#2F7BE6"/><stop offset="0.3" stop-color="#7DB8FF"/><stop offset="1" stop-color="#1E5FBF"/></linearGradient>
<filter id="fBlur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="fGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="fSh" x="-30%" y="-30%" width="160%" height="180%"><feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#000" flood-opacity="0.28"/></filter>
</defs>`;

function nut(cx,yTop,ang,h=130,R=128){{
  let s=`<g filter="url(#fSh)">`;
  for(let k=0;k<6;k++){{
    const a0=ang+k*Math.PI/3,a1=a0+Math.PI/3,mid=a0+Math.PI/6;
    if(Math.sin(mid)<=0.02)continue;
    const x0=cx+R*Math.cos(a0),x1=cx+R*Math.cos(a1);
    const g=Math.round(128+112*Math.pow(Math.sin(mid),1.6));
    s+=`<rect x="${{Math.min(x0,x1)}}" y="${{yTop}}" width="${{Math.abs(x1-x0)+0.8}}" height="${{h}}" fill="rgb(${{g}},${{g+5}},${{g+12}})"/>`;
  }}
  s+=`<rect x="${{cx-R}}" y="${{yTop}}" width="${{2*R}}" height="${{h}}" fill="none" stroke="#3B4046" stroke-width="4" rx="8"/>`;
  s+=`<rect x="${{cx-R+2}}" y="${{yTop+2}}" width="${{2*R-4}}" height="14" fill="rgba(255,255,255,0.45)"/><rect x="${{cx-R+2}}" y="${{yTop+h-16}}" width="${{2*R-4}}" height="14" fill="rgba(0,0,0,0.22)"/></g>`;
  return s;
}}
// o: shake, nutY, ang, grease(fn y->0..1 | number), glue 0..1, cured 0..1, shine (0..1 položaj odsjaja)
function bolt(o){{
  const cx=540+(o.shake||0), top=660, plateY=1180, sw=124, px=150+(o.shake||0)*0.6;
  let s=`<ellipse cx="540" cy="${{plateY+178}}" rx="330" ry="26" fill="rgba(0,0,0,0.16)" filter="url(#fBlur)"/>`;
  s+=`<rect x="${{cx-120}}" y="${{plateY+66}}" width="240" height="88" rx="12" fill="url(#gHead)" stroke="#3B4046" stroke-width="4"/>`;
  s+=`<clipPath id="sh"><rect x="${{cx-sw/2}}" y="${{top}}" width="${{sw}}" height="${{plateY-top+70}}" rx="10"/></clipPath>`;
  s+=`<rect x="${{cx-sw/2}}" y="${{top}}" width="${{sw}}" height="${{plateY-top+70}}" rx="10" fill="url(#gSteel)"/><g clip-path="url(#sh)">`;
  for(let y=top-40;y<plateY+70;y+=22) s+=`<line x1="${{cx-sw/2-4}}" y1="${{y+26}}" x2="${{cx+sw/2+4}}" y2="${{y}}" stroke="#59616A" stroke-width="6" opacity="0.85"/><line x1="${{cx-sw/2-4}}" y1="${{y+33}}" x2="${{cx+sw/2+4}}" y2="${{y+7}}" stroke="#FFFFFF" stroke-width="3" opacity="0.5"/>`;
  if(o.glue>0){{
    const c=o.cured||0;let gh=150*ez(o.glue),gb=plateY;
    if(o.band){{gb=o.band[1];gh=o.band[1]-o.band[0]-6}}
    s+=`<rect x="${{cx-sw/2}}" y="${{gb-gh-6}}" width="${{sw}}" height="${{gh+6}}" fill="url(#gGlue)" opacity="${{0.86-0.1*c}}"/>`;
    for(let y=gb-gh-10;y<gb;y+=22) s+=`<line x1="${{cx-sw/2-4}}" y1="${{y+26}}" x2="${{cx+sw/2+4}}" y2="${{y}}" stroke="#134A9E" stroke-width="5" opacity="0.75"/>`;
    s+=`<rect x="${{cx-sw/2+8}}" y="${{gb-gh-2}}" width="16" height="${{gh}}" fill="#fff" opacity="0.35"/>`;
  }}
  if(o.grease) for(let i=0;i<8;i++){{
    const gy=top+50+i*46+rnd(i+20)*18, g=typeof o.grease=='function'?o.grease(gy):o.grease;
    if(g>0.01) s+=`<ellipse cx="${{cx-40+rnd(i)*80}}" cy="${{gy}}" rx="${{28+rnd(i+5)*22}}" ry="${{17+rnd(i+9)*12}}" fill="#4A2E16" opacity="${{0.82*g}}"/><ellipse cx="${{cx-46+rnd(i)*80}}" cy="${{gy-5}}" rx="${{10}}" ry="${{5}}" fill="#8A5A2E" opacity="${{0.6*g}}"/>`;
  }}
  if(o.shine!=null){{const yy=top+o.shine*560;s+=`<rect x="${{cx-sw/2}}" y="${{yy-40}}" width="${{sw}}" height="80" fill="#fff" opacity="0.55" filter="url(#fBlur)"/>`}}
  s+=`</g><rect x="${{cx-sw/2}}" y="${{top}}" width="${{sw}}" height="${{plateY-top+70}}" rx="10" fill="none" stroke="#3B4046" stroke-width="4"/>`;
  s+=`<rect x="${{px}}" y="${{plateY}}" width="780" height="70" rx="10" fill="url(#gPlate)" stroke="#2C3034" stroke-width="4"/><rect x="${{px+6}}" y="${{plateY+5}}" width="768" height="8" rx="4" fill="rgba(255,255,255,0.28)"/>`;
  if(o.nutY!=null){{
    s+=nut(cx,o.nutY,o.ang||0);
    if(o.glue>0&&o.nutY>plateY-140) s+=`<ellipse cx="${{cx}}" cy="${{o.nutY+2}}" rx="74" ry="9" fill="#4C9BFF" opacity="0.95"/>`;
  }}
  return s;
}}
// kamera: uvećanje oko centra crteža
const svg=(inner,z=1.22,dx=0,dy=0)=>`<svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">${{DEFS}}<g transform="translate(${{540+dx}} ${{1010+dy}}) scale(${{z}}) translate(-540 -1010)">${{inner}}</g></svg>`;
function rings(t,x,y,col=RED){{let s='';for(let i=0;i<3;i++){{const k=(t*1.5+i/3)%1;s+=`<ellipse cx="${{x}}" cy="${{y}}" rx="${{150+k*330}}" ry="${{30+k*70}}" fill="none" stroke="${{col}}" stroke-width="${{10*(1-k)+2}}" opacity="${{0.8*(1-k)}}"/>`}}return s}}
const star=(x,y,r,o)=>`<path d="M${{x}} ${{y-r}} Q${{x}} ${{y}} ${{x+r}} ${{y}} Q${{x}} ${{y}} ${{x}} ${{y+r}} Q${{x}} ${{y}} ${{x-r}} ${{y}} Q${{x}} ${{y}} ${{x}} ${{y-r}}Z" fill="#fff" stroke="#9FD3FF" stroke-width="2" opacity="${{o}}"/>`;
const steps=n=>`<div class="abs" style="right:64px;top:270px;display:flex;gap:10px">${{[1,2,3,4].map(i=>`<div style="width:${{i==n?74:34}}px;height:18px;border-radius:9px;background:${{i<=n?RED:'#D3D6D9'}}"></div>`).join('')}}</div>`;
const head=(t,tag,ttl,n)=>`<div class="tag" style="${{inn(t,0.15)}}">${{tag}}</div><div class="ttl" style="${{inn(t,0.25)}}">${{ttl}}</div>${{n?steps(n):''}}`;
const cap=(t,txt,d=0.7)=>`<div class="cap" style="${{inn(t,d)}}">${{txt}}</div>`;
const R=x=>`<span style="color:${{RED}}">${{x}}</span>`;
const img=(el,o)=>{{el.style.cssText=o?`display:block;left:${{o.x}}px;top:${{o.y}}px;width:${{o.w}}px;height:${{o.h}}px;opacity:${{o.op==null?1:o.op}};transform-origin:${{o.org||'50% 50%'}};transform:${{o.tf||'none'}};filter:drop-shadow(0 14px 18px rgba(0,0,0,0.30));object-fit:contain`:'display:none'}};

// presek navoja pod lupom
function lupa(t){{
  const cx=650,cy=985,Rr=335,per=150,amp=58,gap=44;
  const tri=y=>{{const u=((y%per)+per)%per/per;return (u<0.5?u*4-1:3-u*4)*amp}};
  let L=`M${{cx-Rr-20}} ${{cy-Rr-20}}`,Rp=`M${{cx+Rr+20}} ${{cy-Rr-20}}`,C1='',C2=[];
  for(let y=cy-Rr-20;y<=cy+Rr+20;y+=per/4){{const x=cx+tri(y);L+=` L${{x-gap/2}} ${{y}}`;Rp+=` L${{x+gap/2}} ${{y}}`;C1+=`${{C1?'L':'M'}}${{x-gap/2}} ${{y}} `;C2.push(`L${{x+gap/2}} ${{y}}`)}}
  L+=` L${{cx-Rr-20}} ${{cy+Rr+20}}Z`;Rp+=` L${{cx+Rr+20}} ${{cy+Rr+20}}Z`;
  const chan=C1+C2.reverse().join(' ')+'Z';
  const fill=ez((t-1.0)/1.5), cure=ez((t-2.7)/1.0), op=ez((t-0.35)/0.45);
  const fh=(2*Rr+40)*fill;
  let s=`<g opacity="${{op}}" transform="translate(${{cx}} ${{cy}}) scale(${{0.6+0.4*eb((t-0.35)/0.55)}}) translate(${{-cx}} ${{-cy}})">`;
  s+=`<line x1="330" y1="1050" x2="${{cx-Rr*0.72}}" y2="${{cy+Rr*0.6}}" stroke="#1E2021" stroke-width="8" stroke-dasharray="4 16" stroke-linecap="round"/><circle cx="318" cy="1058" r="46" fill="none" stroke="${{RED}}" stroke-width="8"/>`;
  s+=`<circle cx="${{cx}}" cy="${{cy+18}}" r="${{Rr+10}}" fill="rgba(0,0,0,0.30)" filter="url(#fBlur)"/>`;
  s+=`<clipPath id="lc"><circle cx="${{cx}}" cy="${{cy}}" r="${{Rr}}"/></clipPath><clipPath id="lf"><rect x="${{cx-Rr-30}}" y="${{cy-Rr-20}}" width="${{2*Rr+60}}" height="${{fh}}"/></clipPath>`;
  s+=`<g clip-path="url(#lc)"><rect x="${{cx-Rr}}" y="${{cy-Rr}}" width="${{2*Rr}}" height="${{2*Rr}}" fill="#FFFFFF"/>`;
  s+=`<path d="${{L}}" fill="#C4CAD0"/><path d="${{Rp}}" fill="#7E868E"/>`;
  for(let i=-8;i<10;i++){{s+=`<line x1="${{cx-Rr-40+i*70}}" y1="${{cy+Rr}}" x2="${{cx-Rr+300+i*70}}" y2="${{cy-Rr}}" stroke="rgba(255,255,255,0.10)" stroke-width="16"/>`}}
  s+=`<path d="${{chan}}" fill="#FFFFFF"/>`;
  if(fill>0){{
    const col=`rgb(${{Math.round(76-46*cure)}},${{Math.round(155-70*cure)}},${{Math.round(255-55*cure)}})`;
    s+=`<g clip-path="url(#lf)"><path d="${{chan}}" fill="${{col}}"/>`;
    if(cure<1) for(let i=0;i<14;i++){{const yy=cy-Rr+((t*120+i*53)%(2*Rr));s+=`<circle cx="${{cx+tri(yy)+(rnd(i)-0.5)*20}}" cy="${{yy}}" r="${{4+rnd(i+3)*5}}" fill="#D6EBFF" opacity="${{0.8*(1-cure)}}"/>`}}
    if(cure>0) for(let y=cy-Rr;y<cy+Rr;y+=26){{const x=cx+tri(y);s+=`<line x1="${{x-gap/2+4}}" y1="${{y+10}}" x2="${{x+gap/2-4}}" y2="${{y-10}}" stroke="#0E3F8C" stroke-width="5" opacity="${{cure}}"/>`}}
    s+=`</g>`;
    if(fill<1){{const y=cy-Rr-20+fh;s+=`<ellipse cx="${{cx+tri(y)}}" cy="${{y}}" rx="26" ry="10" fill="#BFE0FF" filter="url(#fGlow)"/>`}}
  }}
  s+=`<path d="${{C1}}" fill="none" stroke="#59616A" stroke-width="5"/><path d="${{'M'+C2.slice().reverse().join(' ').slice(1)}}" fill="none" stroke="#3B4046" stroke-width="5"/>`;
  s+=`<text x="${{cx-Rr+50}}" y="${{cy-40}}" font-family="Titillium Web" font-weight="900" font-size="34" fill="#3B4046">ZAVRTANJ</text><text x="${{cx+Rr-50}}" y="${{cy+70}}" text-anchor="end" font-family="Titillium Web" font-weight="900" font-size="34" fill="#FFFFFF">NAVRTKA</text>`;
  s+=`</g><circle cx="${{cx}}" cy="${{cy}}" r="${{Rr}}" fill="none" stroke="#1E2021" stroke-width="18"/><circle cx="${{cx}}" cy="${{cy}}" r="${{Rr-13}}" fill="none" stroke="#9AA0A6" stroke-width="6"/>`;
  s+=`<path d="M${{cx-Rr+70}} ${{cy-150}} A${{Rr-60}} ${{Rr-60}} 0 0 1 ${{cx-90}} ${{cy-Rr+62}}" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity="0.55"/></g>`;
  return s;
}}

const S={{
intro:t=>{{const w=(txt,d,col)=>`<div style="display:block;color:${{col||'#1E2021'}};transform-origin:0 60%;${{pop(t,d)}}">${{txt}}</div>`;
 return `<div class="tag" style="${{inn(t,0.05)}}">POKAZNI VIDEO</div>
<div class="abs" style="left:64px;top:350px;font-weight:900;font-size:156px;line-height:0.94;text-transform:uppercase">${{w('Kako',0.15)}}${{w('radi',0.32)}}${{w('Loctite',0.55,RED)}}${{w('243?',0.72,RED)}}</div>
<div class="abs" style="left:64px;top:985px;width:520px;font-weight:600;font-size:44px;line-height:1.25;color:#4A4F54;${{inn(t,1.1)}}">Zavrtanj koji se ne odvrće od vibracija – u 4 koraka.</div>`}},
problem:t=>{{const sh=Math.sin(t*78)*10*cl(t/0.4)*(t<3.1?1:0.3),k=ez((t-0.5)/2.0),fly=eo((t-2.5)/0.7);
 const ny=1050-k*330-fly*520, nx=fly*260, rot=fly*140;
 return head(t,'PROBLEM','Bez '+R('lepka'))+svg(rings(t,540,1215)+bolt({{shake:sh}})+`<g transform="translate(${{nx}} 0) rotate(${{rot}} ${{540+sh}} ${{ny+65}})" opacity="${{1-ez((t-3.0)/0.3)}}">${{nut(540+sh,ny,-k*8)}}</g>`,1.22,Math.sin(t*61)*4,Math.cos(t*53)*4)
 +`<div class="abs" style="left:150px;top:820px;transform-origin:50% 50%;${{pop(t,2.75)}}"><div style="transform:rotate(-8deg);border:10px solid ${{RED}};color:${{RED}};border-radius:20px;padding:6px 34px;font-weight:900;font-size:96px;background:rgba(255,255,255,0.92);box-shadow:0 14px 30px rgba(213,65,58,0.3)">ODVRNULA SE!</div></div>`
 +cap(t,'Mašina vibrira – navrtka se <b>sama odvrne</b>.')}},
ocisti:t=>{{const k=ez((t-0.8)/2.1),sy=700+k*330,on=t>0.8&&t<3.0;let m='<g filter="url(#fBlur)">',st='';
 if(on)for(let i=0;i<70;i++){{const p=(t*2.4+rnd(i))%1;m+=`<circle cx="${{425+p*190}}" cy="${{sy+(rnd(i+50)-0.5)*230*p}}" r="${{8+rnd(i+7)*16}}" fill="#BFE3FF" opacity="${{0.85*(1-p)}}"/>`}}
 m+='</g>';
 for(let i=0;i<9;i++){{const y=720+i*48,a=cl((sy-y)/60);if(a>0)st+=star(500+rnd(i+3)*90,y,10+12*Math.abs(Math.sin(t*5+i*1.7)),a*(0.4+0.6*Math.abs(Math.sin(t*5+i*1.7))))}}
 return head(t,'KORAK 1','Očisti '+R('navoj'),1)+svg(bolt({{grease:y=>1-ez((sy-y+70)/110),shine:t>3.0?(t-3.0)/0.7:null}})+m+st)
 +cap(t,'<b>LOCTITE 7063</b> skida ulje i mast, suši se za oko 1 minut i ne ostavlja trag.')}},
nanesi:t=>{{const g=ez((t-1.25)/1.9);let d='';
 for(let i=0;i<5;i++){{const p=(t-1.0-i*0.42)/0.38;if(p>0&&p<1){{const yy=875+p*p*210,st=1+p*0.5;d+=`<g filter="url(#fGlow)"><path d="M${{640-p*45}} ${{yy}} q${{-17}} ${{26*st}} 0 ${{40*st}} q17 ${{-14*st}} 0 ${{-40*st}}z" fill="#4C9BFF" stroke="#1E5FBF" stroke-width="3"/></g>`}}
  const q=(t-1.38-i*0.42)/0.3;if(q>0&&q<1)d+=`<ellipse cx="595" cy="1090" rx="${{20+q*60}}" ry="${{6+q*14}}" fill="none" stroke="#7DB8FF" stroke-width="${{6*(1-q)}}" opacity="${{1-q}}"/>`}}
 return head(t,'KORAK 2','Nanesi '+R('lepak'),2)+svg(bolt({{glue:g}})+d)
 +`<div class="abs chip" style="left:64px;top:900px;${{pop(t,1.2)}}">nekoliko kapi<br>je dovoljno</div>`
 +cap(t,'Nekoliko kapi <b>LOCTITE 243</b> na navoj – tamo gde dolazi navrtka.')}},
zavrni:t=>{{const k=ez((t-0.5)/2.0),hit=(t-2.5)/0.5,ny=560+k*490;
 return head(t,'KORAK 3','Zavrni '+R('navrtku'),3)+svg(bolt({{glue:1,nutY:ny,ang:k*16}})
 +(k<1?`<g opacity="0.95"><path d="M${{742}} ${{ny+115}} a74 74 0 1 1 -8 -64" fill="none" stroke="${{RED}}" stroke-width="13" stroke-linecap="round" stroke-dasharray="330" stroke-dashoffset="${{-(t*220)%60}}"/><path d="M712 ${{ny+30}} l30 22 l-38 16z" fill="${{RED}}"/></g>`:'')
 +(hit>0&&hit<1?`<ellipse cx="540" cy="1180" rx="${{140+hit*320}}" ry="${{16+hit*40}}" fill="none" stroke="#4C9BFF" stroke-width="${{14*(1-hit)}}" opacity="${{1-hit}}"/>`:''),1.22,0,hit>0&&hit<0.25?8:0)
 +cap(t,'Zavrni kao i uvek – lepak se razlije po <b>celom navoju</b>.')}},
lupa:t=>{{const sl=ez(t/0.5);
 return head(t,'ŠTA SE DEŠAVA?','Pod '+R('lupom'))+svg(`<g transform="translate(${{-sl*235}} ${{sl*40}}) translate(540 1010) scale(${{1-0.22*sl}}) translate(-540 -1010)">${{bolt({{glue:1,nutY:1050,ang:16}})}}</g>`+lupa(t),1.0,0,0)
 +`<div class="abs" style="left:64px;top:1340px;display:flex;gap:16px;align-items:center;font-weight:900;font-size:36px"><div class="chip" style="${{pop(t,1.2)}}">bez vazduha</div><div style="${{pop(t,1.6)}}">+</div><div class="chip" style="${{pop(t,1.7)}}">metal</div><div style="${{pop(t,2.7)}}">=</div><div class="chip" style="background:#1E5FBF;border-color:#1E5FBF;color:#fff;${{pop(t,2.8)}}">STVRDNE</div></div>`
 +cap(t,'U navoju nema vazduha, pa lepak tu <b>stvrdne u čvrstu plastiku</b> i popuni svaki zazor.',0.9)}},
cekaj:t=>{{const k=ez((t-0.5)/2.5),pct=Math.round(k*100),c=2*Math.PI*118,a=k*Math.PI*6-Math.PI/2;
 const ring=`<g filter="url(#fSh)"><circle cx="855" cy="800" r="140" fill="#FFFFFF"/></g><circle cx="855" cy="800" r="118" fill="none" stroke="#E3E6E8" stroke-width="20"/><circle cx="855" cy="800" r="118" fill="none" stroke="${{k<0.45?'#F0B429':'#2E8B57'}}" stroke-width="20" stroke-linecap="round" stroke-dasharray="${{c}}" stroke-dashoffset="${{c*(1-k)}}" transform="rotate(-90 855 800)"/><line x1="855" y1="800" x2="${{855+80*Math.cos(a)}}" y2="${{800+80*Math.sin(a)}}" stroke="${{RED}}" stroke-width="9" stroke-linecap="round"/><line x1="855" y1="800" x2="${{855+50*Math.cos(a/12)}}" y2="${{800+50*Math.sin(a/12)}}" stroke="#1E2021" stroke-width="11" stroke-linecap="round"/><circle cx="855" cy="800" r="11" fill="#1E2021"/>`;
 return head(t,'KORAK 4','Pusti da '+R('stvrdne'),4)+svg(bolt({{glue:1,cured:k,nutY:1050,ang:16}})+ring)
 +`<div class="abs" style="left:64px;top:690px;width:330px"><div style="font-weight:700;font-size:30px;color:#6B7075;${{inn(t,0.4)}}">ČVRSTOĆA SPOJA</div><div style="font-weight:900;font-size:120px;line-height:1;color:${{k<0.45?'#E0A100':'#2E8B57'}};${{inn(t,0.4)}}">${{pct}}%</div><div style="height:22px;border-radius:11px;background:#E3E6E8;overflow:hidden;${{inn(t,0.4)}}"><div style="width:${{pct}}%;height:100%;background:linear-gradient(90deg,#F0B429,#2E8B57)"></div></div>
 <div style="margin-top:26px;display:flex;flex-direction:column;gap:14px;align-items:flex-start;white-space:nowrap;font-size:30px"><div class="chip" style="font-size:30px;padding:8px 18px;transform-origin:0 50%;background:#F0B429;border-color:#F0B429;${{pop(t,1.0)}}"><b style="font-weight:900">10 min</b> – već drži</div><div class="chip" style="font-size:30px;padding:8px 18px;transform-origin:0 50%;background:#2E8B57;border-color:#2E8B57;color:#fff;${{pop(t,2.5)}}"><b style="font-weight:900">24 h</b> – puna čvrstoća</div></div></div>`
 +cap(t,'Posle 10 minuta spoj drži, posle 24 sata ima <b>punu čvrstoću</b>.')}},
rezultat:t=>{{const on=t<3.2,sh=on?Math.sin(t*78)*10*cl(t/0.4):0,b=(t-1.5)/0.9;let pr='';
 if(b>0&&b<1)for(let i=0;i<18;i++){{const a=i/18*6.283,r=90+eo(b)*190;pr+=`<circle cx="${{900+Math.cos(a)*r}}" cy="${{830+Math.sin(a)*r}}" r="${{10*(1-b)+2}}" fill="${{i%2?'#2E8B57':'#F0B429'}}" opacity="${{1-b}}"/>`}}
 return head(t,'REZULTAT','Drži '+R('čvrsto'))+svg((on?rings(t,540,1215,'#9AA0A6'):'')+bolt({{shake:sh,glue:1,cured:1,nutY:1050,ang:16}}),1.22,on?Math.sin(t*61)*4:0,on?Math.cos(t*53)*4:0)
 +`<svg class="abs" style="left:0;top:0" width="1080" height="1920">${{pr}}</svg><div class="abs" style="left:810px;top:740px;width:180px;height:180px;border-radius:50%;background:#2E8B57;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:120px;color:#fff;box-shadow:0 14px 30px rgba(46,139,87,0.45);${{pop(t,1.5)}}">✓</div>`
 +`<div class="abs" style="left:64px;top:690px;display:flex;flex-direction:column;gap:16px;align-items:flex-start"><div class="chip" style="${{pop(t,1.9)}}">navoji do <b style="font-weight:900">M36</b></div><div class="chip" style="${{pop(t,2.2)}}"><b style="font-weight:900">−55 do +180 °C</b></div><div class="chip" style="${{pop(t,2.5)}}">skida se <b style="font-weight:900">ključem</b></div></div>`
 +cap(t,'Vibracije je ne odvrću – a kad treba, skida se <b>običnim ključem</b>.')}},
kraj:t=>`<div class="abs" style="left:64px;top:280px;font-weight:900;font-size:116px;line-height:0.95;text-transform:uppercase"><div style="transform-origin:0 60%;${{pop(t,0.2)}}">Očisti.</div><div style="transform-origin:0 60%;${{pop(t,0.45)}}">Nanesi.</div><div style="transform-origin:0 60%;color:${{RED}};${{pop(t,0.7)}}">Zavrni.</div></div>
<div class="abs" style="left:64px;right:64px;top:700px;height:270px;box-sizing:border-box;background:#1E2021;border:12px solid #9AA0A6;border-radius:22px;padding:0 0 0 48px;display:flex;flex-direction:column;justify-content:center;box-shadow:0 18px 40px rgba(0,0,0,0.25);${{inn(t,1.0)}}"><div style="font-weight:600;font-size:42px;color:#AEB4BA">LOCTITE 243 i 7063 na stanju:</div><div style="font-weight:900;font-size:120px;line-height:1.05;color:${{RED}}">e-lager.rs</div></div>
<div class="abs" style="left:64px;top:1020px;width:520px;height:90px;box-sizing:border-box;background:#645CA7;border-radius:999px;padding:0 30px;display:flex;align-items:center;gap:18px;${{pop(t,1.4)}}">${{VIBER}}<div style="font-weight:700;font-size:38px;color:#FFFFFF">VIBER 066 574 4628</div></div>
<div class="abs" style="left:64px;top:1128px;width:520px;height:90px;box-sizing:border-box;background:#459A61;border-radius:999px;padding:0 30px;display:flex;align-items:center;gap:18px;${{pop(t,1.6)}}">${{PHONE}}<div style="font-weight:700;font-size:38px;color:#FFFFFF">POZOVI 066 574 4628</div></div>`
}};


// ---- sprej: dva prolaza (dole pa gore) ----
const spY=t=>t<1.9?700+ez((t-0.7)/1.2)*330:1030-ez((t-1.9)/1.1)*330;
const spOn=t=>t>0.7&&t<3.0;
const tPass=y=>{{for(let q=0.7;q<1.9;q+=0.02)if(spY(q)>=y-20)return q;return 1.9}};
S.ocisti=t=>{{const sy=spY(t),on=spOn(t),ox=428;let m='',dr='',st='';
 const grease=y=>{{const a=Math.max(ez((spY(Math.min(t,1.9))-y+70)/110)*(t>0.7?1:0),ez((t-1.9)/0.3)),b=t>1.9?ez((y-sy+70)/110):0;return cl(1-0.6*a-0.4*b)}};
 if(on){{
  const fl=0.75+0.25*rnd(Math.floor(t*30));
  m+=`<linearGradient id="gCone" gradientUnits="userSpaceOnUse" x1="${{ox}}" y1="0" x2="${{ox+210}}" y2="0"><stop offset="0" stop-color="#EAF6FF" stop-opacity="1"/><stop offset="0.45" stop-color="#8CC8FF" stop-opacity="0.8"/><stop offset="1" stop-color="#8CC8FF" stop-opacity="0"/></linearGradient>`;
  m+=`<g filter="url(#fBlur)" opacity="${{fl}}"><path d="M${{ox}} ${{sy-5}} L${{ox+250}} ${{sy-135}} L${{ox+250}} ${{sy+135}} L${{ox}} ${{sy+5}}Z" fill="url(#gCone)"/></g>`;
  // brze kapljice sa tragom
  for(let i=0;i<90;i++){{const pp=(t*4.5+rnd(i))%1,a=(rnd(i+9)-0.5)*0.95,r=pp*(150+rnd(i+2)*70),x=ox+10+Math.cos(a)*r,y=sy+Math.sin(a)*r,L=14+rnd(i+4)*18;
   m+=`<line x1="${{x}}" y1="${{y}}" x2="${{x-Math.cos(a)*L}}" y2="${{y-Math.sin(a)*L}}" stroke="${{i%3?'#6FB6F5':'#FFFFFF'}}" stroke-width="${{2+rnd(i+6)*3}}" stroke-linecap="round" opacity="${{0.95*(1-pp*pp)}}"/>`}}
  // oblak na mestu udara
  m+=`<g filter="url(#fBlur)">`;
  for(let i=0;i<16;i++){{const pp=(t*1.7+rnd(i+30))%1,a=rnd(i+40)*6.283;m+=`<circle cx="${{545+Math.cos(a)*pp*120}}" cy="${{sy+Math.sin(a)*pp*90-pp*40}}" r="${{22+pp*58}}" fill="#B5DCFF" opacity="${{0.7*(1-pp)}}"/>`}}
  m+=`</g>`;
  // kapljice koje se odbijaju
  for(let i=0;i<14;i++){{const pp=(t*2.6+rnd(i+60))%1,dir=i%2?1:-1,x=540+dir*(62+pp*120),y=sy+(rnd(i+70)-0.5)*120-Math.sin(pp*3.14)*50+pp*90;m+=`<circle cx="${{x}}" cy="${{y}}" r="${{5*(1-pp)+2}}" fill="#BFE3FF" opacity="${{1-pp}}"/>`}}
  // linije pritiska kod mlaznice
  m+=`<circle cx="${{ox+6}}" cy="${{sy}}" r="${{10+6*fl}}" fill="#fff" opacity="0.9" filter="url(#fGlow)"/>`;
 }}
 // prljavština koja curi niz navoj
 for(let i=0;i<8;i++){{const gy=710+i*46+rnd(i+20)*18,ti=tPass(gy),q=t-ti;if(q>0&&q<1.5){{const x=540-40+rnd(i)*80,y0=gy,y1=Math.min(1178,gy+q*q*420),o=cl(1.5-q)*0.8;
   dr+=`<line x1="${{x}}" y1="${{y0}}" x2="${{x}}" y2="${{y1}}" stroke="#6B4423" stroke-width="7" stroke-linecap="round" opacity="${{o*0.5}}"/><ellipse cx="${{x}}" cy="${{y1}}" rx="7" ry="11" fill="#5B3A1E" opacity="${{o}}"/>`}}}}
 for(let i=0;i<12;i++){{const y=715+i*38,a=1-grease(y);if(a>0.5){{const tw=Math.abs(Math.sin(t*5+i*1.7));st+=star(495+rnd(i+3)*90,y,8+14*tw,(a-0.5)*2*(0.35+0.65*tw))}}}}
 return head(t,'KORAK 1','Očisti '+R('navoj'),1)+svg(bolt({{grease:grease,shine:t>3.05?(t-3.05)/0.6:null}})+`<clipPath id="shk"><rect x="478" y="660" width="124" height="520"/></clipPath><g clip-path="url(#shk)">${{dr}}</g>`+m+st)
 +cap(t,'<b>LOCTITE 7063</b> skida ulje i mast, suši se za oko 1 minut i ne ostavlja trag.')}};
// ---- kapi lepka: kap se formira, otkine, padne i razlije po navoju ----
const DN=5,D0=0.95,DP=0.5,TIPX=640,TIPY=874,LX=600,LY=1105;
S.nanesi=t=>{{let d='',g=0;
 for(let i=0;i<DN;i++){{const q=t-D0-i*DP;
  if(q>0&&q<0.24){{const r=6+20*eo(q/0.24);d+=`<g filter="url(#fGlow)"><ellipse cx="${{TIPX-3}}" cy="${{TIPY+r*0.9}}" rx="${{r*0.82}}" ry="${{r}}" fill="#4C9BFF" stroke="#1E5FBF" stroke-width="2.5"/><ellipse cx="${{TIPX-7}}" cy="${{TIPY+r*0.6}}" rx="${{r*0.25}}" ry="${{r*0.35}}" fill="#fff" opacity="0.8"/></g>`}}
  else if(q>=0.24&&q<0.5){{const f=(q-0.24)/0.26,ff=f*f,x=TIPX-3+(LX-TIPX+3)*f,y=TIPY+16+(LY-TIPY-26)*ff,stt=1+ff*1.1;
   d+=`<g filter="url(#fGlow)"><path d="M${{x}} ${{y-34*stt}} C${{x+23}} ${{y-3}} ${{x+23}} ${{y+23}} ${{x}} ${{y+23}} C${{x-23}} ${{y+23}} ${{x-23}} ${{y-3}} ${{x}} ${{y-34*stt}}Z" fill="#4C9BFF" stroke="#1E5FBF" stroke-width="2.5"/><ellipse cx="${{x-8}}" cy="${{y+4}}" rx="6" ry="9" fill="#fff" opacity="0.85"/></g><line x1="${{x}}" y1="${{y-24*stt}}" x2="${{x+(TIPX-LX)*0.06}}" y2="${{y-24*stt-30*ff}}" stroke="#7DB8FF" stroke-width="3" opacity="${{0.5*ff}}"/>`}}
  else if(q>=0.5&&q<0.95){{const f=(q-0.5)/0.45;
   d+=`<ellipse cx="${{LX-8}}" cy="${{LY}}" rx="${{16+eo(f)*64}}" ry="${{8+eo(f)*20}}" fill="none" stroke="#9CCBFF" stroke-width="${{7*(1-f)}}" opacity="${{1-f}}"/>`;
   for(let j=0;j<6;j++){{const a=-0.3-j*0.5,v=70+rnd(i*7+j)*70,px=LX+Math.cos(a)*v*f,py=LY+Math.sin(a)*v*f+220*f*f;d+=`<circle cx="${{px}}" cy="${{py}}" r="${{5*(1-f)+1.5}}" fill="#4C9BFF" opacity="${{1-f}}"/>`}}}}
  g+=ez((q-0.5)/0.7)/DN;
 }}
 const h=75*eo(g);let wick='';
 if(g>0&&g<1){{for(let j=0;j<3;j++){{const u=(t*0.9+j/3)%1,yy=LY-h+u*2*h;wick+=`<ellipse cx="${{600-u*110}}" cy="${{yy+ (u-0.5)*-26}}" rx="12" ry="7" fill="#D6EBFF" opacity="0.9" filter="url(#fGlow)"/>`}}}}
 return head(t,'KORAK 2','Nanesi '+R('lepak'),2)+svg(bolt(g>0?{{glue:1,band:[LY-h,LY+h]}}:{{}})+`<clipPath id="shk2"><rect x="478" y="660" width="124" height="520"/></clipPath><g clip-path="url(#shk2)">${{wick}}</g>`+d)
 +`<div class="abs chip" style="left:64px;top:900px;${{pop(t,1.4)}}">nekoliko kapi<br>je dovoljno</div>`
 +cap(t,'Nekoliko kapi <b>LOCTITE 243</b> na navoj – tamo gde dolazi navrtka.')}};
window.draw=(name,t)=>{{
 const d=DUR[name];
 $('c').innerHTML=S[name](t);
 $('bg').style.transform=`translate(${{(t*6)%40}}px,${{(t*6)%40}}px)`;
 // prelaz: crveni kosi panel
 let w='';const a=name!='intro'?1-eo(t/0.38):0,b=name!='kraj'?eo((t-(d-0.3))/0.3):0;
 if(a>0.001)w=`<div class="abs" style="left:-400px;top:0;width:1900px;height:1920px;background:linear-gradient(90deg,#1E2021 0,#1E2021 12%,${{RED}} 12%);transform:translateX(${{-(1-a)*1900}}px) skewX(-12deg)"></div>`;
 else if(b>0.001)w=`<div class="abs" style="left:-400px;top:0;width:1900px;height:1920px;background:linear-gradient(90deg,#1E2021 0,#1E2021 12%,${{RED}} 12%);transform:translateX(${{(1-b)*1900}}px) skewX(-12deg)"></div>`;
 $('wipe').innerHTML=w;
 // zraci iza flašice u uvodu
 const ry=$('rays');
 if(name=='intro')ry.style.cssText=`display:block;position:absolute;left:480px;top:760px;width:800px;height:800px;border-radius:50%;opacity:${{0.55*ez((t-0.5)/0.6)}};background:repeating-conic-gradient(from ${{t*25}}deg,rgba(213,65,58,0.0) 0deg 12deg,rgba(213,65,58,0.28) 12deg 24deg);-webkit-mask-image:radial-gradient(circle,#000 20%,transparent 68%)`;
 else ry.style.cssText='display:none';
 const m=$('m'),p1=$('p1'),p2=$('p2');
 if(name=='intro'){{const k=eo((t-0.9)/0.6);img(m,{{x:20,y:1160+(1-k)*200,w:520,h:527,op:cl((t-0.9)/0.3)}});
  const kb=eb((t-0.6)/0.7);img(p1,{{x:726,y:770+Math.sin(t*2.2)*14,w:296,h:840,op:cl((t-0.6)/0.2),tf:`scale(${{t<0.6?0:kb}}) rotate(${{6+Math.sin(t*1.6)*2}}deg)`}});img(p2,null)}}
 else if(name=='kraj'){{const k=eo((t-0.3)/0.6);img(m,{{x:500,y:1060+(1-k)*200,w:610,h:618,op:cl((t-0.3)/0.3)}});
  img(p1,{{x:90,y:1262,w:127,h:360,op:cl((t-1.8)/0.2),tf:`scale(${{t<1.8?0:eb((t-1.8)/0.5)}})`,org:'50% 100%'}});img(p2,{{x:250,y:1262,w:152,h:360,op:cl((t-2.0)/0.2),tf:`scale(${{t<2.0?0:eb((t-2.0)/0.5)}})`,org:'50% 100%'}})}}
 else if(name=='nanesi'){{const k=eo((t-0.25)/0.55);let sq=0;for(let i=0;i<DN;i++){{const q=t-D0-i*DP;if(q>-0.05&&q<0.3)sq=Math.sin((q+0.05)/0.35*3.14159)}}img(m,null);img(p2,null);img(p1,{{x:662-88,y:839,w:176,h:500,op:cl((t-0.25)/0.2),org:'50% 0',tf:`translate(${{(1-k)*320}}px,${{-(1-k)*160}}px) rotate(${{-118-30*k}}deg) scale(${{1-0.07*sq}},${{1+0.02*sq}})`}})}}
 else if(name=='ocisti'){{const sy=spY(t),ny=1010+(sy-1010)*1.22,e=eo((t-0.2)/0.45),on=spOn(t);img(m,null);img(p1,null);img(p2,{{x:223-(1-e)*300+(on?rnd(Math.floor(t*30))*3:0),y:ny-15+(on?4:0),w:177,h:420,op:cl((t-0.2)/0.2),tf:'none'}})}}
 else{{img(m,null);img(p1,null);img(p2,null)}}
}};
</script></body></html>'''


def sound(out):
    total = sum(d for _, d in SCENES)
    st, t = {}, 0
    for n, d in SCENES:
        st[n] = t
        t += d
    parts, labels = [], []

    def add(expr, at, dur, vol, post=""):
        i = len(parts)
        parts.append(f"aevalsrc='{expr}':s=44100:d={dur}{post},volume={vol},adelay={int(at*1000)}:all=1[a{i}]")
        labels.append(f"[a{i}]")
    # podloga: tihi akord + puls
    add("(sin(2*PI*110*t)+0.7*sin(2*PI*164.81*t)+0.6*sin(2*PI*220*t)+0.4*sin(2*PI*329.63*t))*(0.6+0.4*sin(2*PI*0.25*t))", 0, total, 0.045)
    add("sin(2*PI*(52+40*exp(-30*mod(t\\,0.6)))*mod(t\\,0.6))*exp(-9*mod(t\\,0.6))", 0, total, 0.30)
    add("(random(0)*2-1)*exp(-60*mod(t+0.3\\,0.6))", 0, total, 0.05, ",highpass=f=6000")
    # prelazi (šum koji prolazi)
    for n, _ in SCENES[1:]:
        add("(random(0)*2-1)*sin(PI*t/0.6)*sin(PI*t/0.6)", st[n] - 0.3, 0.6, 0.30, ",bandpass=f=1400:w=1200")
    for n in ("ocisti", "nanesi", "zavrni", "cekaj"):
        add("sin(2*PI*880*t)*exp(-30*t)", st[n] + 0.3, 0.25, 0.5)
    # vibracija
    add("sin(2*PI*58*t)*(0.6+0.4*sin(2*PI*13*t))", st["problem"] + 0.2, 3.0, 0.40)
    add("sin(2*PI*58*t)*(0.6+0.4*sin(2*PI*13*t))", st["rezultat"] + 0.2, 3.0, 0.40)
    add("sin(2*PI*(260-180*t)*t)*exp(-5*t)", st["problem"] + 2.75, 0.6, 0.6)
    # sprej
    add("(random(0)*2-1)*min(1\\,t*8)*min(1\\,(2.3-t)*8)", st["ocisti"] + 0.7, 2.3, 0.24, ",highpass=f=3500")
    # kapi
    for i in range(5):
        add("sin(2*PI*(900+600*t*8)*t)*exp(-40*t)", st["nanesi"] + 0.95 + 0.5 + i * 0.5, 0.15, 0.4)
    add("sin(2*PI*120*t)*exp(-18*t)+0.5*(random(0)*2-1)*exp(-60*t)", st["zavrni"] + 2.5, 0.4, 0.7)
    # lupa: uspon pa „klik“
    add("sin(2*PI*(300+250*t)*t)*0.5*min(1\\,t*4)*min(1\\,(1.5-t)*4)", st["lupa"] + 1.0, 1.5, 0.12)
    add("(sin(2*PI*1568*t)+0.5*sin(2*PI*2093*t))*exp(-7*t)", st["lupa"] + 2.8, 0.9, 0.35)
    add("(sin(2*PI*1318*t)+0.6*sin(2*PI*1760*t)+0.4*sin(2*PI*2637*t))*exp(-4*t)", st["rezultat"] + 1.5, 1.4, 0.5)
    add("(sin(2*PI*880*t)+0.6*sin(2*PI*1318*t))*exp(-4*t)", st["kraj"] + 0.2, 1.4, 0.3)
    fc = ";".join(parts) + ";" + "".join(labels) + f"amix=inputs={len(labels)}:normalize=0,afade=t=in:d=0.3,afade=t=out:st={total-0.8}:d=0.8,alimiter=limit=0.9[a]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-filter_complex", fc, "-map", "[a]", "-t", str(total), "-c:a", "aac", "-b:a", "160k", out], check=True)


async def main(out, probe):
    os.makedirs(out, exist_ok=True)
    page_file = os.path.join(out, "_reel.html")
    open(page_file, "w").write(HTML)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": W, "height": H})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("file://" + os.path.abspath(page_file))
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(300)
        if probe:
            for n, d in SCENES:
                for frac in (0.04, 0.5, 0.86):
                    await pg.evaluate(f"draw('{n}',{d*frac})")
                    await pg.wait_for_timeout(50)
                    await pg.screenshot(path=os.path.join(out, f"probe_{n}_{int(frac*100)}.jpg"), type="jpeg", quality=80)
            print("greške:", errs[:3])
            await b.close()
            return
        files = []
        only = [x for x in os.environ.get("SAMO", "").split(",") if x]
        for n, d in SCENES:
            fin = os.path.join(out, f"_{n}.mp4")
            if only and n not in only and os.path.exists(fin):
                files.append(fin)
                continue
            fd = os.path.join(out, "_f_" + n)
            os.makedirs(fd, exist_ok=True)
            for i in range(round(d * FPS)):
                await pg.evaluate(f"draw('{n}',{i/FPS})")
                await pg.screenshot(path=os.path.join(fd, f"{i:04d}.jpg"), type="jpeg", quality=92)
            tmp, fin = os.path.join(out, f"_{n}.tmp.mp4"), os.path.join(out, f"_{n}.mp4")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", os.path.join(fd, "%04d.jpg"), "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], check=True)
            os.rename(tmp, fin)
            shutil.rmtree(fd)
            files.append(fin)
        await pg.evaluate("draw('intro',2.5)")
        await pg.screenshot(path=os.path.join(out, "naslovna.jpg"), type="jpeg", quality=92)
        await b.close()
    lst = os.path.join(out, "_list.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in files))
    sound(os.path.join(out, "_zvuk.m4a"))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", os.path.join(out, "_zvuk.m4a"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", os.path.join(out, "reel.tmp.mp4")], check=True)
    os.rename(os.path.join(out, "reel.tmp.mp4"), os.path.join(out, "reel.mp4"))
    for f in [lst, os.path.join(out, "_zvuk.m4a"), page_file]:
        os.remove(f)

asyncio.run(main(sys.argv[1], len(sys.argv) > 2))
print("ok")
