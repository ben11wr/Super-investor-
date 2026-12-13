def svg(bg1,bg2,yel,ora,tow,out,outline=None,ray='#ffe08a',rayop=.6,sea=None,waves=None):
    ol=f' stroke="{outline}" stroke-width="5" stroke-linejoin="round"' if outline else ''
    seaS=(f'<path d="M0 418 Q64 404 128 418 T256 418 T384 418 T512 418 L512 512 L0 512 Z" fill="{sea}"/>'
      +(f'<path d="M0 418 Q64 404 128 418 T256 418 T384 418 T512 418" fill="none" stroke="{waves}" stroke-width="5" stroke-linecap="round" opacity=".9"/>'
        f'<path d="M40 450 q24 -12 48 0 t48 0" fill="none" stroke="{waves}" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
        f'<path d="M250 446 q24 -12 48 0 t48 0" fill="none" stroke="{waves}" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
        f'<path d="M140 480 q24 -12 48 0 t48 0" fill="none" stroke="{waves}" stroke-width="5" stroke-linecap="round" opacity=".5"/>'
        f'<path d="M370 482 q24 -12 48 0 t48 0" fill="none" stroke="{waves}" stroke-width="5" stroke-linecap="round" opacity=".5"/>' if waves else '')) if sea else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient>
 <linearGradient id="ray" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{ray}" stop-opacity="{rayop}"/><stop offset="1" stop-color="{ray}" stop-opacity="0"/></linearGradient>
 <radialGradient id="gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d2" stop-opacity=".95"/><stop offset=".45" stop-color="#ffe08a" stop-opacity=".45"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></radialGradient>
 <clipPath id="t"><path d="M341 190 L387 190 L398 386 Q398 400 384 400 L344 400 Q330 400 330 386 Z"/></clipPath>
</defs>
<rect width="512" height="512" fill="url(#bg)"/>
{seaS}
<!-- rayons -->
<path d="M352 150 L60 70 L60 132 Z" fill="url(#ray)"/>
<!-- barres -->
<rect x="114" y="280" width="68" height="120" rx="18" fill="{yel}"/>
<rect x="222" y="214" width="68" height="186" rx="18" fill="{ora}"/>
<!-- le phare : la plus grande barre -->
<g clip-path="url(#t)"><rect x="320" y="185" width="90" height="220" fill="{tow}"/><rect x="320" y="240" width="90" height="28" fill="#e4572e"/><rect x="320" y="310" width="90" height="28" fill="#e4572e"/></g>
{f'<path d="M341 190 L387 190 L398 386 Q398 400 384 400 L344 400 Q330 400 330 386 Z" fill="none"{ol}/>' if outline else ''}
<circle cx="364" cy="150" r="64" fill="url(#gl)"/>
<rect x="334" y="180" width="60" height="12" rx="5" fill="{tow}"{ol}/>
<rect x="344" y="136" width="40" height="44" rx="7" fill="#ffe08a"{ol}/>
<rect x="361" y="136" width="6" height="44" fill="#ecb64a"/>
<path d="M336 138 Q364 100 392 138 Z" fill="#e4572e"{ol}/>
<circle cx="364" cy="106" r="5" fill="#e4572e"/>
</svg>'''
V={'clair':svg('#fbf7ef','#efe6d4','#f2b632','#e4572e','#fffaf0','clair',outline='#14224a',ray='#f0a92b',rayop=.55,sea='#b8cfe2',waves='#7fa3c8'),
   'moyen':svg('#aab7cd','#8d9fbf','#ffe08a','#e4572e','#fbf7ef','moyen',outline='#13214a',ray='#ffecaa',rayop=.85,sea='#7c95bd',waves='#c3d3ec'),
   'sombre':svg('#0f1b3d','#1d386c','#ffe08a','#e4572e','#f3eee3','sombre',ray='#ffffff',rayop=.5,sea='#16306a',waves='#5f86c9')}
for k,v in V.items():open(f'v_{k}.svg','w').write(v)
# maskable (sombre/clair) : contenu réduit
for k in ['clair']:
    s=V[k];i=s.find('<!-- rayons -->');j=s.rfind('</svg>')
    open(f'v_{k}_m.svg','w').write(s[:i]+'<g transform="translate(256 256) scale(.82) translate(-256 -256)">'+s[i:j]+'</g></svg>')
