import sys
sys.path.insert(0,'/tmp')
P=lambda pts,f,o=None:'<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" fill="{f}"'+(f' opacity="{o}"' if o else '')+'/>'
# rocher de la scène, mis à l'échelle de l'icône
exec(open('/tmp/rock.py').read().split("v=sys.argv[1]")[0])
S=1.6;X=lambda x:364+(x-6-75)*S;Y=lambda y:400+(y-274)*S
import re
def scale(svgtxt,dy=0):
    def f(m):
        pts=[tuple(map(float,p.split(','))) for p in m.group(1).split()]
        return 'points="'+' '.join(f'{X(x):.1f},{Y(y+dy):.1f}' for x,y in pts)+'"'
    return re.sub(r'points="([^"]*)"',f,svgtxt)
C={'rockl':'#75716c','rock':'#55524e','rock2':'#3a3835','rock3':'#262422'}
def col(t):
    for k,v in C.items():t=t.replace(f'var(--{k})',v)
    return t
rock=col(scale(base()))+col(scale(steps(),-11))+col(scale(cracks()))
T="M341 190 L387 190 L398 386 Q398 400 384 400 L344 400 Q330 400 330 386 Z"
sea='<path d="M0 418 Q64 404 128 418 T256 418 T384 418 T512 418 L512 512 L0 512 Z" fill="#16306a"/>'+''.join(
 f'<path d="{d}" fill="none" stroke="#5f86c9" stroke-width="5" stroke-linecap="round" opacity="{o}"/>' for d,o in [
 ("M0 418 Q64 404 128 418 T256 418 T384 418 T512 418",".9"),("M40 450 q24 -12 48 0 t48 0",".7"),("M250 446 q24 -12 48 0 t48 0",".7"),("M140 480 q24 -12 48 0 t48 0",".5"),("M370 482 q24 -12 48 0 t48 0",".5")])
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1b3d"/><stop offset="1" stop-color="#1d386c"/></linearGradient>
 <linearGradient id="ray" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity=".5"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
 <radialGradient id="gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d2" stop-opacity=".9"/><stop offset=".45" stop-color="#ffe08a" stop-opacity=".4"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></radialGradient>
 <clipPath id="t"><path d="{T}"/></clipPath>
 <linearGradient id="sh" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#0b1430" stop-opacity=".12"/><stop offset=".12" stop-color="#0b1430" stop-opacity="0"/><stop offset=".3" stop-color="#fff" stop-opacity=".3"/><stop offset=".55" stop-color="#0b1430" stop-opacity="0"/><stop offset="1" stop-color="#0b1430" stop-opacity=".34"/></linearGradient>
 <linearGradient id="dm" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#f2774f"/><stop offset=".45" stop-color="#e4572e"/><stop offset="1" stop-color="#a93a1a"/></linearGradient>
</defs>
<rect width="512" height="512" fill="url(#bg)"/>
{sea}
<path d="M352 150 L60 70 L60 132 Z" fill="url(#ray)"/>
<rect x="114" y="280" width="68" height="120" rx="18" fill="#ffe08a"/>
<rect x="222" y="214" width="68" height="186" rx="18" fill="#e4572e"/>
<g clip-path="url(#t)"><rect x="320" y="185" width="90" height="220" fill="#f3eee3"/><rect x="320" y="240" width="90" height="28" fill="#e4572e"/><rect x="320" y="310" width="90" height="28" fill="#e4572e"/><rect x="320" y="185" width="90" height="220" fill="url(#sh)"/><rect x="320" y="192" width="90" height="8" fill="#0b1430" opacity=".18"/></g>
<circle cx="364" cy="150" r="64" fill="url(#gl)"/>
<rect x="344" y="128" width="40" height="54" rx="5" fill="#f2b13c"/><rect x="350" y="134" width="28" height="42" rx="4" fill="#ffcf61"/><rect x="361.5" y="128" width="5" height="54" fill="#d98f1f"/>
<path d="M334 132 Q364 84 394 132 Z" fill="url(#dm)"/>
<rect x="331" y="180" width="66" height="13" rx="4" fill="#f3eee3"/><rect x="331" y="187" width="66" height="6" rx="2.5" fill="#0b1430" opacity=".2"/>
<path d="M331 163 L397 163 M333 163 L333 180 M348.5 163 L348.5 180 M364 163 L364 180 M379.5 163 L379.5 180 M395 163 L395 180" stroke="#2a2f3d" stroke-width="4" stroke-linecap="round" fill="none"/>
{rock}
<path d="M0 424 Q64 412 128 424 T256 424 T384 424 T512 424 L512 512 L0 512 Z" fill="#16306a"/>
{''.join(f'<path d="{d}" fill="none" stroke="#5f86c9" stroke-width="5" stroke-linecap="round" opacity="{o}"/>' for d,o in [("M240 424 Q288 412 336 424 T432 424",".9"),("M40 450 q24 -12 48 0 t48 0",".7"),("M250 450 q24 -12 48 0 t48 0",".7"),("M140 482 q24 -12 48 0 t48 0",".5"),("M370 484 q24 -12 48 0 t48 0",".5")])}
</svg>'''
open('v_sombre2.svg','w').write(svg)
s=svg;i=s.find('<path d="M352 150');j=s.rfind('</svg>')
open('v_sombre2_m.svg','w').write(s[:i]+'<g transform="translate(256 256) scale(.82) translate(-256 -256)">'+s[i:j]+'</g></svg>')
