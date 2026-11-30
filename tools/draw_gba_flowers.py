"""Three separate kapok drawings fitted by hand to the retained C919 photo.

Coordinates below refer to crop (1220,510,1640,662) of ZSWZSteven 1996482.
Only cubic/straight vector paths are used; no photograph is embedded.
"""
from pathlib import Path

def path(d,fill):return f'<path d="{d}" fill="{fill}"/>'
def stamens(root,tips,width=1.6):
 p=[];rx,ry=root
 for x,y in tips:
  p.append(f'<path d="M{rx} {ry}Q{(rx+x)/2} {(ry+y)/2+3} {x} {y+9}" fill="none" stroke="#16885c" stroke-width="{width}"/>')
  p.append(f'<path d="M{x} {y+10}Q{x-1.2} {y+4} {x-2} {y}" fill="none" stroke="#ce0730" stroke-width="3.4" stroke-linecap="round"/>')
 return ''.join(p)

def artwork():
 p=['<g id="three-photo-fitted-kapoks" transform="translate(12.72,4.74) scale(-.0224,-.0175)">']
 # Aft flower: almost side-on, folded blue petal stands vertically in front.
 p += [path('M67 116C72 96 73 77 83 59C89 49 98 45 107 42C101 54 101 75 106 95L115 129C94 126 81 121 67 116Z','#ca3948'),
 path('M83 62Q91 49 107 42L95 70L88 91L78 103Z','#ec9893'),
 path('M89 68L96 71L103 95L110 122L88 113L80 90Z','#db6c72'),
 path('M39 86C31 77 35 69 45 67C55 67 65 84 70 99L62 116Z','#d95667'),
 path('M44 69Q53 72 60 86L50 83Z','#f09b95'),
 path('M68 117C47 115 35 120 25 122C33 129 54 130 73 124Z','#c82d56')]
 p.append(stamens((64,108),[(32,89),(38,78),(46,69),(56,65),(67,65)],1.45))
 p += [path('M65 118C53 110 46 94 52 82C55 74 63 72 69 77C77 83 75 100 81 114L96 132C82 131 72 125 65 118Z','#286d94'),
 path('M55 83C52 94 55 106 65 118L68 89L66 76Q59 73 55 83Z','#5e9bb4'),
 path('M68 89L70 118L83 125L77 105L74 89Z','#367d9e'),
 path('M55 118C64 125 72 128 85 131L103 137L78 139L56 130L38 124Z','#127c61'),
 path('M78 128L105 126L132 139L102 139Z','#075544')]
 # Central flower: the highest pale petal, angular red back petal, pink cup.
 p += [path('M229 112C231 94 225 78 230 59C234 40 239 24 254 15C250 30 251 46 253 62L248 90L243 110Z','#edaaa3'),
 path('M230 59L250 36L253 62L243 75L238 103L230 93Z','#e28b87'),
 path('M243 75L253 62L248 90L243 110L236 104Z','#d57578'),
 path('M233 110C244 83 259 65 279 54C296 45 311 47 320 56C312 64 290 67 275 78C264 88 257 102 254 115C259 126 270 132 278 137C267 141 249 126 239 119Z','#bf0935'),
 path('M247 83L266 60L279 54L275 78L260 98L253 114L239 108Z','#dc4655'),
 path('M258 100L275 78L294 68L285 82L271 94Z','#ad1739'),
 path('M211 103C197 92 178 90 168 96C159 102 160 119 174 131C186 126 205 122 218 118Z','#397c9f'),
 path('M168 98Q157 113 174 131L181 120L181 101Z','#70a6b6'),
 path('M181 101L205 100L217 111L202 122L174 131L181 120Z','#2e658a'),
 path('M184 100L207 106L215 115L199 109Z','#4e90a8')]
 p.append(stamens((220,96),[(174,78),(177,66),(185,48),(198,44),(212,36),(225,34),(239,38)],1.65))
 p += [path('M211 101C209 92 214 85 221 84C230 84 236 92 237 101Z','#ac1437'),
 path('M214 105C226 99 248 94 257 101C265 107 254 115 240 120L248 136C237 139 221 133 210 126C196 118 194 109 214 105Z','#df7294'),
 path('M214 105C229 101 245 100 257 103L250 109L231 111Z','#eb8ba2'),
 path('M200 115C211 109 229 111 240 120L248 136C235 136 213 129 200 115Z','#ec96ad'),
 path('M237 123L248 136L242 124L252 114Z','#cf4f75'),
 path('M242 129C258 136 271 138 282 135L298 140L277 145L243 143L229 137Z','#13764f')]
 # Forward flower: low, wide, tilted cup, not a small copy of the centre one.
 p += [path('M328 112C316 104 304 91 292 87C292 80 301 79 311 83C322 89 330 101 339 109Z','#cc485d'),
 path('M298 87L310 87L325 103L321 108Z','#ed9295'),
 path('M334 111C344 94 361 73 378 74C387 74 392 78 392 84C386 92 371 94 359 104L350 115Z','#b62240'),
 path('M344 99L360 83L368 76L367 92L355 103Z','#d35d6d')]
 p.append(stamens((331,109),[(298,89),(303,77),(309,69),(317,66),(326,70),(336,75)],1.35))
 p += [path('M326 115C338 102 352 95 362 96C378 99 365 110 352 115L345 123C335 123 330 120 326 115Z','#df85a8'),
 path('M337 104L353 100L363 99L363 105L345 109Z','#ed9bb8'),
 path('M326 115L345 123L352 115L360 110L340 113Z','#c96f9b'),
 path('M341 124C324 122 294 112 287 102C303 96 327 107 346 119Z','#377e9d'),
 path('M291 102L315 107L328 118L313 112Z','#529bb2'),
 path('M312 106L334 115L346 119L341 124L328 118Z','#276185'),
 path('M339 125L350 119L358 125L351 134L332 132Z','#0c7150')]
 p.append('</g>');return ''.join(p)

def front_egret():
 # Measured pose: high wing extends toward the nose/forward door, away from 中.
 return '<g id="front-egret" transform="translate(7.57,6.04) scale(-.0224,-.020)"><path fill="#fffdf2" d="M40 63C52 65 65 60 75 56L60 47Q54 43 48 45L58 41Q64 39 70 44L80 48C98 36 116 22 132 15L140 13C127 28 110 40 94 50L88 59L101 68L95 78Q83 74 76 66L68 64C58 69 46 72 38 70L35 66Z"/></g>'

def ship():
 # Ship between the pylons; white deckhouse, stepped stern and red details.
 return '''<g id="bridge-ship" transform="translate(13.00,3.77) scale(-.017,.017)">
 <path d="M-46 0H46L34-13H-29Z" fill="#fffaf0"/>
 <path d="M-27 0V16H3V26H27V0Z" fill="#fffaf0"/>
 <path d="M-2 26H35V30H-2Z" fill="#fffaf0"/>
 <path d="M-22 9H-4V14H-22ZM7 19H23V23H7Z" fill="#91cfdd"/>
 <path d="M-37-5H39L34-9H-32Z" fill="#ed80b8"/>
 <path d="M28 11V23H31V13H37V10Z" fill="#d82849"/>
 <path d="M28 30V39" stroke="#b92946" stroke-width="1.6"/>
 </g>'''

def save_sources(folder):
 for name,art in [('flowers_redrawn',artwork()),('front_egret_redrawn',front_egret()),('bridge_ship_redrawn',ship())]:
  (folder/f'{name}.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38.9 4.6" width="3890" height="460"><g transform="translate(0,6.3) scale(1,-1)">'+art+'</g></svg>',encoding='utf8')
