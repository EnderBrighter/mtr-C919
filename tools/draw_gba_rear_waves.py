"""Rear-body wave ribbons, hand-fitted to the Yaxaii C919 photograph.

Stations/heights share the airframe atlas. The crest below/between the mascots
is a continuous, tapered S curve; the pale ribbons are closed Bezier shapes.
"""

def rear_waves():
 return '''<g id="rear-mascot-wave-ribbons">
 <!-- The upper navy edge rises behind the pink mascot's feet, then dips
      under the white mascot before joining the aft-door breaking crests. -->
 <path d="M18.0 3.15C20.3 3.22 21.5 3.58 23.1 3.58C24.0 3.58 24.5 3.60 25.1 3.38C26.4 2.92 27.8 2.90 29.4 3.17C31.0 3.35 32.0 4.10 33.1 4.24C35.0 4.65 36.4 3.86 38.9 4.09V1.7H18Z" fill="#0b2455"/>
 <!-- Narrow cyan edge beneath the skyline: no broad straight teal belt. -->
 <path d="M18 3.29C20.3 3.35 21.5 3.70 23.1 3.69C24.0 3.69 24.5 3.71 25.1 3.49C26.4 3.04 27.8 3.02 29.4 3.29C31 3.48 32 4.22 33.1 4.36C35 4.77 36.4 3.98 38.9 4.21V4.09C36.4 3.86 35 4.65 33.1 4.24C32 4.10 31 3.35 29.4 3.27C27.8 2.90 26.4 2.92 25.1 3.38C24.5 3.60 24 3.58 23.1 3.58C21.5 3.58 20.3 3.22 18 3.15Z" fill="#65cbd7"/>
 <!-- Slender pale crest, peaking between the two mascots. -->
 <path d="M18.5 2.56C21.2 2.22 22.9 3.10 24.6 3.23C25.8 3.36 27.3 2.73 29.5 2.85C31.0 2.88 32.0 3.69 33.0 3.88C34.5 4.16 36.0 3.64 38.9 3.79V3.66C36 3.51 34.6 4.04 33.0 3.76C31.9 3.55 31 2.73 29.5 2.73C27.3 2.61 25.8 3.24 24.6 3.11C22.9 2.98 21.2 2.16 18.5 2.56Z" fill="#d7f0e6"/>
 <!-- Lower rolling ribbon: broad at the rising crest, narrowing beneath
      the white mascot, with a second softer blue edge on its underside. -->
 <path d="M18 1.91C21.1 1.74 22.9 2.35 24.6 2.73C25.8 3.00 27.4 2.39 29.2 2.25C30.8 2.10 32.1 2.89 33.3 3.24C35.3 3.83 36.8 3.11 38.9 3.31V3.07C36.8 2.86 35.3 3.59 33.3 2.99C32 2.61 30.8 1.93 29.2 2.02C27.4 2.12 25.8 2.72 24.6 2.47C22.9 2.09 21.1 1.55 18 1.81Z" fill="#387c98"/>
 <path d="M18 1.96C21.1 1.84 22.9 2.49 24.6 2.87C25.8 3.13 27.4 2.54 29.2 2.39C30.8 2.24 32.1 3.03 33.3 3.38C35.3 3.97 36.8 3.25 38.9 3.45V3.31C36.8 3.11 35.3 3.83 33.3 3.24C32.1 2.89 30.8 2.10 29.2 2.25C27.4 2.39 25.8 3.00 24.6 2.73C22.9 2.35 21.1 1.74 18 1.91Z" fill="#c2ded7"/>
 </g>'''

def save_source(folder):
 (folder/'rear_mascot_waves_redrawn.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="3890" height="460" viewBox="0 0 38.9 4.6"><g transform="translate(0,6.3) scale(1,-1)">'+rear_waves()+'</g></svg>',encoding='utf8')
