from pathlib import Path
p=Path('tools/svg_marks.py');s=p.read_text(encoding='utf-8-sig').replace('import re','import re,math').replace("'T':2}","'T':2,'A':7}")
s=s.replace("  else:raise ValueError(up)",'''  elif up=='A':
   rx,ry,deg,large,sweep,ex,ey=v;p=point(ex,ey);rx=abs(rx);ry=abs(ry);phi=math.radians(deg);cp=math.cos(phi);sp=math.sin(phi)
   xp=cp*(x-p[0])/2+sp*(y-p[1])/2;yp=-sp*(x-p[0])/2+cp*(y-p[1])/2
   lam=xp*xp/(rx*rx)+yp*yp/(ry*ry)
   if lam>1:rx*=math.sqrt(lam);ry*=math.sqrt(lam)
   fac=math.sqrt(max(0,(rx*rx*ry*ry-rx*rx*yp*yp-ry*ry*xp*xp)/(rx*rx*yp*yp+ry*ry*xp*xp))) * (-1 if large==sweep else 1)
   cxp=fac*rx*yp/ry;cyp=-fac*ry*xp/rx;cx=cp*cxp-sp*cyp+(x+p[0])/2;cy=sp*cxp+cp*cyp+(y+p[1])/2
   starta=math.atan2((yp-cyp)/ry,(xp-cxp)/rx);enda=math.atan2((-yp-cyp)/ry,(-xp-cxp)/rx);delta=(enda-starta)%math.tau
   if not sweep:delta-=math.tau
   for j in range(1,17):
    a=starta+delta*j/16;pts.append((cx+cp*rx*math.cos(a)-sp*ry*math.sin(a),cy+sp*rx*math.cos(a)+cp*ry*math.sin(a)))
   pos=p;lastc=None
  else:raise ValueError(up)''');p.write_text(s,encoding='utf8')
