"""30 x 20 construction grid from the published national flag drawing rules."""
from PIL import Image,ImageDraw
import math
def flag_tile():
 im=Image.new('RGBA',(900,600),(219,23,37,255));draw=ImageDraw.Draw(im)
 inner=math.cos(2*math.pi/5)/math.cos(math.pi/5)
 for cx,cy,r,angle in [(5,5,3,-math.pi/2)]+[(x,y,1,math.atan2(5-y,5-x)) for x,y in [(10,2),(12,4),(12,7),(10,9)]]:
  points=[((cx+math.cos(angle+i*math.pi/5)*r*(1 if i%2==0 else inner))*30,(cy+math.sin(angle+i*math.pi/5)*r*(1 if i%2==0 else inner))*30) for i in range(10)]
  draw.polygon(points,fill=(255,222,47,255))
 return im
