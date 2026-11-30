"""Photo-anchored vector study, deliberately kept DEMO.

References: Planespotters 1996482 (ZSWZSteven), 1977109 (Yaxaii),
1991059 (Jacobjun), originals and provenance in references/user.
This redraw is NOT a COMAC/airline paint master. No A350 artwork is used.
"""
from pathlib import Path
from draw_gba_flowers import artwork as front_flowers,front_egret,ship,save_sources
from draw_gba_rear_waves import rear_waves,save_source as save_rear_waves
R=Path(__file__).resolve().parents[1];D=R/'references/branding/gba_vector';D.mkdir(exist_ok=True)

def flower(st,z,scale=1):
 # Five unequal folded kapok petals and long, individually drawn stamens.
 p=[f'<g transform="translate({st},{z}) scale({scale})">']
 petals=[('#b71131','M0 0C-.33 .40-1.17 .62-1.35 .94C-1.63 1.38-.83 1.33-.40 .78L.16 .04Z'),
 ('#ef5365','M0 0C-.31 .59-.64 1.58-.46 1.86C-.10 1.78 .20 .78 .20 .10Z'),
 ('#c51939','M.01 .03C.35 .80 .95 1.42 1.44 1.26C1.58 .99 .82 .60 .29-.04Z'),
 ('#ee8a8a','M-.03-.03C.48 .63 .94 .78 1.16 .48C1.27 .13 .70 .04 .23-.21Z'),
 ('#d73b65','M.08-.08C-.45 .42-.91 .35-.94 .06C-.91-.20-.37-.27 .08-.28Z')]
 for col,d in petals:p.append(f'<path fill="{col}" d="{d}"/>')
 for dx,h in [(-.72,.94),(-.53,1.10),(-.34,1.24),(-.12,1.30),(.10,1.31),(.32,1.20),(.51,1.06),(.69,.87)]:
  p.append(f'<path d="M.06 .02Q{dx*.6} .48 {dx} {h}" stroke="#078b61" stroke-width=".036" fill="none"/><path d="M{dx} {h-.04}v.18" stroke="#d11936" stroke-width=".065" stroke-linecap="round"/>')
 p.append('<path d="M-.12-.06C-.77 .19-.85 .64-.58 .75C-.18 .91 .25 .28 .31-.06Z" fill="#366b87"/><path d="M-.12-.06Q-.63 .17-.58 .75Q-.36 .36 .10 .09Z" fill="#5599af"/><path d="M-.28-.16Q.09-.47 .64-.24L.26-.02Z" fill="#13816e"/></g>')
 return ''.join(p)

def mascot(st,z,pink=False,turn=1):
 # Contours fitted in a local 100 x 120 drawing to the Yaxaii rear-body crop.
 # Both characters have two eyes, highlights, muzzle, hands, feet and crest.
 col='#ee91c9' if pink else '#fffdf0';edge='#bd5c9d' if pink else '#79b8c7'
 return f'''<g transform="translate({st-.72},{z+1.30}) scale(.0145,-.0145)" stroke="{edge}" stroke-width="1.2" stroke-linejoin="round">
 <path d="M43 16C34 8 39 0 46 3L51 13C50 0 58 1 59 7L56 17" fill="#f4485f"/>
 <path d="M53 14C63 3 69 13 63 18Z" fill="#17b28d"/>
 <path d="M29 87Q15 92 12 105Q22 113 38 105L66 105Q78 114 88 104Q82 91 70 87" fill="{col}"/>
 <path d="M31 68C12 67 9 76 3 74Q-3 87 22 90L28 100Q51 114 72 99L76 88Q94 91 100 77Q102 72 94 73L78 77L73 63Z" fill="{col}"/>
 <path d="M49 16C18 15 10 36 12 59C11 79 29 87 52 86C78 87 91 75 91 55C93 32 77 16 49 16Z" fill="{col}"/>
 <path d="M25 57C29 55 36 60 40 66Q52 72 64 63Q77 53 82 61L83 71Q70 88 49 85Q24 84 19 73Z" fill="#fffbee" stroke="none"/>
 <ellipse cx="31" cy="53" rx="5" ry="7" fill="#152b54" stroke="none"/>
 <ellipse cx="72" cy="54" rx="5" ry="7" fill="#152b54" stroke="none"/>
 <ellipse cx="33" cy="50" rx="1.8" ry="2.4" fill="white" stroke="none"/><ellipse cx="74" cy="51" rx="1.8" ry="2.4" fill="white" stroke="none"/>
 <path d="M43 70Q50 76 58 70" fill="none" stroke="#382e58" stroke-width="2" stroke-linecap="round"/>
 <path d="M29 87Q49 95 72 87L69 100Q48 106 30 99Z" fill="#fffbee" stroke="none"/>
 <path d="M46 89l-5 7h7l7-8-5-2Z" fill="#40b592" stroke="none"/><path d="M48 91l8 2-4 6h-7Z" fill="#e97984" stroke="none"/>
 <path d="M18 91Q42 107 76 96L96 105L78 103Q45 112 18 98Z" fill="#e52a73" stroke="none"/>
 </g>'''

def bird(st,z,scale=1):
 # Broad wings, neck, beak and forked tail, traced from the forward white egret.
 return f'<path transform="translate({st},{z}) scale({scale})" d="M-.86 .20C-.66 .25-.43 .14-.14-.08L.02-.12C.16 .04 .34 .30 .62 .42L.98 .47L.77 .29L.42 .15L.24-.06L.17-.16L.43-.29L.51-.40L.31-.34L.14-.25L.02-.24L-.12-.30L-.37-.20L-.61-.17L-.49-.06L-.28-.06C-.47 .08-.67 .14-.86 .20Z" fill="#fffdf2"/>'


def side_svg(side):
 # Station zero is nose. Heights are metres; UV baking later compensates for
 # the different horizontal and vertical pixel densities of the body atlas.
 p=['<svg xmlns="http://www.w3.org/2000/svg" width="3890" height="460" viewBox="0 0 38.9 4.6">',
 '<title>B-658W photo-anchored livery study — DEMO, not an official paint file</title>',
 '<g transform="translate(0,6.3) scale(1,-1)">',
 '<rect x="0" y="1.7" width="38.9" height="4.6" fill="#f3b8dc"/>',
 # Blue roof and forebody with distinct curved boundaries, not a linear gradient.
 '<path d="M0 1.7H17C16 3.0 15 4.4 18.8 6.3H0Z" fill="#33b5dd"/>',
 '<path d="M0 4.18C3.3 4.22 4.6 4.34 6.6 4.91C8.5 5.52 10.0 5.40 12.2 5.47C14.5 5.6 16 5.97 16.9 6.3H0Z" fill="#078fd0"/>',
 '<path d="M0 3.22C2.7 3.4 4.5 3.9 6.1 4.13C7.0 4.28 7.7 4.39 8.3 4.60C6.4 3.08 4.0 2.41 0 2.54Z" fill="#8bdfed"/>',
 '<path d="M14.3 6.3C12.4 5.63 14.8 5.53 14.7 4.39C14.5 3.22 19.9 2.55 21.2 1.7H29V6.3Z" fill="#f596d0"/>',
 '<path d="M18.5 6.3C17.4 5.8 16.8 5.4 17.7 4.8C18.6 4.23 20 4.07 21.4 4.17C20.5 5.08 20.7 5.48 22.1 6.3Z" fill="#b899d2"/>',
 '<path d="M14.9 6.3C14.5 5.67 15.8 5.35 17.8 5.45C18.7 5.53 19.5 5.91 20.2 6.3Z" fill="#078fd0"/>',
 '<ellipse cx="28.2" cy="4.64" rx="3.35" ry="1.72" fill="#fce7ec"/>',
 '<path d="M30.0 6.3C31.0 5.82 34.0 5.65 38.9 5.53V6.3Z" fill="#f48bc9"/>',
 # Preserve forebody waves; replace the former straight rear belt separately.
 '<defs><clipPath id="forebody-waves"><rect x="0" y="1.7" width="18" height="4.6"/></clipPath></defs>',
 '<g clip-path="url(#forebody-waves)">',
 '<path d="M0 2.44C7.2 1.84 11.5 3.05 18.2 3.13C23.0 2.28 28.2 2.21 31.8 3.87C34 4.82 36.3 3.47 38.9 4.09V1.7H0Z" fill="#0d285b"/>',
 '<path d="M0 2.66C6.6 2.02 11.4 3.27 17.2 3.43C23.5 2.43 27.9 2.42 31.5 4.18C34.7 5.1 35.7 3.58 38.9 4.29V3.94C35.6 3.30 34.1 4.68 31.7 3.88C27.4 2.09 23.4 2.03 17.2 3.09C11.3 2.91 7.1 1.75 0 2.31Z" fill="#317e9b"/>',
 '<path d="M7 2.07C15 2.91 16.7 2.73 22.9 2.23C27.2 1.95 30.8 2.72 33.2 3.62C35.0 4.13 37 3.55 38.9 3.68V3.42C36.7 3.35 35.6 3.84 33.1 3.22C29.3 1.95 25.9 1.78 22.9 1.91C16.6 2.37 14 2.60 7 1.83Z" fill="#d1eee6"/>',
 '<path d="M2.4 2.36C8.3 2.42 11.5 3.84 16.2 3.65C21.7 3.43 24.0 2.77 29.6 3.23C32.6 3.57 33.8 4.30 35.1 4.22" fill="none" stroke="#4ccbd2" stroke-width=".24"/>','</g>',rear_waves()]
 # Bridge: the forebody span crosses the windows; separate mast positions are
 # fitted to the two supplied sides, rather than mirroring a whole photograph.
 mast1,mast2=11.4,14.7
 p.append('<path d="M7.7 2.96C10 2.87 13.2 2.86 16.4 3.00" fill="none" stroke="#f7c732" stroke-width=".19"/>')
 p.append(ship())
 for st,top in [(mast1,6.04),(mast2,5.45)]:
  peak=st-.80 if st==mast1 else st-.27
  p.append(f'<path d="M{st-.20} 2.90L{peak-.13} {top}M{st+.20} 2.90L{peak+.13} {top}M{st-.14} 3.54L{peak+.08} {top-.35}M{st+.10} 3.55L{peak-.10} {top-.35}" fill="none" stroke="#ffdc39" stroke-width=".085"/>')
  for n in range(1,9):
   for sign in [-1,1]:
    dest=st+sign*n*.36;p.append(f'<path d="M{peak} {top-.12-n*.023}L{dest} 2.96" fill="none" stroke="#ffe884" stroke-width=".024"/>')
 # Three breaking crests traced from the retained 132 x 121 rear-body crop.
 # Each stripe is a closed tapered ribbon, sharing the same measured landmarks.
 p.append('<g transform="translate(29.35,6.18) scale(.043,-.037)">')
 wave_paths=[
 ('#4dcbd9','M0 121C27 108 63 108 86 84C105 66 109 59 102 48C103 31 98 16 86 8C73-2 59 6 58 20C54 34 63 46 75 42C86 39 85 25 77 24C86 34 76 42 69 36C61 30 66 18 75 19C91 20 96 39 94 51C105 66 84 90 61 99Z'),
 ('#e3f7ef','M6 120C36 107 68 106 91 80C108 61 104 57 100 48C102 28 89 8 75 9C62 9 59 21 62 30C60 16 74 9 85 18C95 26 98 39 96 49C104 60 97 73 85 84C63 104 33 111 6 120Z'),
 ('#00629d','M14 116C46 104 76 99 91 78C104 63 98 57 96 50C99 33 89 16 77 15C66 12 61 23 65 31C62 20 74 14 83 22C93 31 94 40 93 51C100 63 92 78 78 89C58 103 36 110 14 116Z'),
 ('#8bdfdf','M22 111C51 99 75 91 86 76C96 62 91 55 90 47C92 32 83 22 75 22C67 21 65 30 69 34C68 26 76 23 81 29C86 35 84 43 78 44C87 57 84 68 76 77C62 92 44 102 22 111Z'),
 ('#009bd0','M20 114C45 102 69 94 82 77C93 64 89 52 78 44C90 42 87 27 78 26C88 34 77 44 70 36C69 43 76 47 79 52C90 74 55 100 20 114Z'),
 ('#056ca9','M9 119C35 107 67 102 79 84C90 68 82 56 67 48L48 44C68 43 88 52 91 63C96 84 58 107 9 119Z'),
 ('#dff4ec','M2 121C28 109 67 96 74 77C81 58 63 46 46 45C58 40 80 52 84 65C89 86 52 109 2 121Z'),
 ('#57c9d1','M1 121C25 107 54 97 62 81C72 60 57 49 46 46C62 48 74 62 69 79C63 99 27 112 1 121Z'),
 ('#00619f','M0 117C28 104 47 95 52 80C59 64 46 55 36 60C28 63 27 73 34 76C24 76 21 67 27 60C38 48 57 57 58 72C62 91 30 108 0 117Z'),
 ('#d8f3e9','M0 114C22 104 44 91 44 78C45 64 33 60 31 68C32 60 43 61 48 70C56 87 29 106 0 114Z'),
 ('#4ac6d7','M0 109C23 99 37 87 35 77C29 84 16 81 13 73C8 59 20 49 32 53C16 44 4 55 6 69C5 82 20 87 31 80C28 92 12 102 0 109Z')]
 for col,path in wave_paths:p.append(f'<path fill="{col}" d="{path}"/>')
 p.append('</g>')
 p.append(front_flowers())
 p.append(flower(19.2,2.53,.55))
 # Pearl River Delta skyline: Canton Tower lattice, stepped towers and wheel.
 p.append('<g fill="#ed2698" stroke="#ef4aaf" stroke-width=".025"><path d="M26 3.0V3.46H26.22V3.68H26.43V3.44H26.73V3.91H26.94V3.40H27.18V3.72H27.40V3.44H27.64V4.20H27.88V3.46H28.08V4.33H28.24V3.51H28.49L28.65 3.81L28.83 3.57V3.1H29.09V4.09H29.30V3.50H29.54V4.29H29.79V3.38H30.15V3.08Z"/><path d="M28.25 3.10Q28.56 3.79 28.39 4.57H28.53Q28.38 3.76 28.67 3.10Z"/><path d="M28.46 4.48V4.87" fill="none"/><circle cx="30.16" cy="3.60" r=".49" fill="none" stroke-width=".07"/></g>')
 for n in range(12):
  import math
  x=30.16+.49*math.cos(n*math.pi/6);y=3.6+.49*math.sin(n*math.pi/6)
  p.append(f'<path d="M30.16 3.60L{x} {y}" stroke="#ed2698" stroke-width=".025"/>')
 # Rear photo: pink mascot is under window 32; white mascot under 41/42,
 # clearly forward of the aft passenger door, with heads closer to windows.
 p += [mascot(23.75,3.15,True),mascot(29.20,2.98,False)]
 p.append(front_egret())
 for st,z,sc in [(8.4,4.58,.47),(11.4,4.96,.40),(17.6,4.04,.55),(30.1,5.40,.46)]:p.append(bird(st,z,sc))
 p+=['</g></svg>'];return ''.join(p)

def tail_svg(side):
 return '''<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1220" viewBox="0 0 9 6.1"><title>B-658W tail colour study — DEMO</title><g transform="translate(-30,11.95) scale(1,-1)"><rect x="30" y="5.85" width="9" height="6.1" fill="#078fd0"/><path d="M30 5.8V10.8C31.8 11.7 32.6 9.0 33.4 10.25C34.4 11.2 34.7 9.5 35.3 9.95C36.0 10.5 36.7 8.9 39 8.8V5.8Z" fill="#a373c8"/><path d="M30 6.2C32.2 8.1 33.0 5.9 34.5 6.8C36.3 7.9 37.4 6.3 39 6.9V5.8H30Z" fill="#f16ac3"/><path d="M30.8 5.8L36.8 11.95H37.0L31.15 5.8Z" fill="#f7f9f1"/></g></svg>'''

def generate():
 save_sources(D)
 save_rear_waves(D)
 for side in [0,1]:
  (D/f'body_{side}.svg').write_text(side_svg(side),encoding='utf8')
  (D/f'tail_{side}.svg').write_text(tail_svg(side),encoding='utf8')
 return D

if __name__=='__main__':print(generate())
