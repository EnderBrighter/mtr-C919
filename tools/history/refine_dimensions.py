from pathlib import Path
p=Path('tools/build_c919.py');s=p.read_text(encoding='utf8').replace("[6.4+i*.75 for i in range(32)]","[6.4+i*.56 for i in range(43)]").replace("for offset in [-w-.045,w+.045]:","for offset in ([-w-.20,w+.20] if rad>.5 else [-w-.045,w+.045]):").replace("('top',(0,0,80),(0,0,0),45)","('top',(0,0,80),(0,0,0),66)")
p.write_text(s,encoding='utf8')
