# Simple SVG path tessellation for public vector marks used in this asset pipeline.
import re,math
from PIL import Image,ImageDraw

def svg_mark(path,size,color):
 s=path.read_text();d=re.search(r'<path[^>]*d="([^"]+)"',s)[1];tok=re.findall(r'[a-zA-Z]|[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?',d)
 i=0;cmd=None;pos=(0.,0.);start=pos;lastc=None;polys=[];pts=[]
 counts={'M':2,'L':2,'H':1,'V':1,'C':6,'S':4,'Q':4,'T':2,'A':7}
 while i<len(tok):
  if tok[i].isalpha():cmd=tok[i];i+=1
  if cmd.upper()=='Z':
   if pts:polys.append(pts);pts=[]
   pos=start;cmd=None;continue
  up=cmd.upper();n=counts[up];v=list(map(float,tok[i:i+n]));i+=n;rel=cmd.islower();x,y=pos
  def point(a,b):return (a+x,b+y) if rel else (a,b)
  if up=='M':
   if pts:polys.append(pts)
   pos=point(*v);start=pos;pts=[pos];cmd='l' if rel else 'L'
  elif up in ['L','H','V']:
   pos=point(*v) if up=='L' else ((x+v[0] if rel else v[0],y) if up=='H' else (x,y+v[0] if rel else v[0]));pts.append(pos);lastc=None
  elif up in ['C','S']:
   if up=='C':c1=point(v[0],v[1]);c2=point(v[2],v[3]);p=point(v[4],v[5])
   else:c1=(2*x-lastc[0],2*y-lastc[1]) if lastc else pos;c2=point(v[0],v[1]);p=point(v[2],v[3])
   for j in range(1,17):
    t=j/16;u=1-t;pts.append((u**3*x+3*u*u*t*c1[0]+3*u*t*t*c2[0]+t**3*p[0],u**3*y+3*u*u*t*c1[1]+3*u*t*t*c2[1]+t**3*p[1]))
   pos=p;lastc=c2
  elif up=='A':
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
  else:raise ValueError(up)
 if pts:polys.append(pts)
 im=Image.new('RGBA',(size,size));dr=ImageDraw.Draw(im)
 for p in polys:dr.polygon([(a/24*size,b/24*size) for a,b in p],fill=color)
 return im
