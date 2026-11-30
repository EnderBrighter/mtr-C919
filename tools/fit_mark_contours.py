"""Corner-aware outline fitting, with tolerance measured in source pixels.

Straight printed strokes stay straight. Curved runs receive tangent handles;
sharp corners and the C919's deliberate feather notches remain sharp.
"""
import cv2
import numpy as np

def fitted_path(contour,tolerance):
 pts=cv2.approxPolyDP(contour,tolerance,True)[:,0,:].astype(float)
 if len(pts)<3:return ''
 smooth=[]
 for i,p in enumerate(pts):
  a=p-pts[i-1];b=pts[(i+1)%len(pts)]-p
  cosine=np.dot(a,b)/max(1e-9,np.linalg.norm(a)*np.linalg.norm(b))
  smooth.append(cosine>np.cos(np.deg2rad(34)))
 d=f'M{pts[0,0]:.2f},{pts[0,1]:.2f}'
 for i,p in enumerate(pts):
  j=(i+1)%len(pts);q=pts[j];length=np.linalg.norm(q-p)
  if not smooth[i] and not smooth[j]:
   d+=f'L{q[0]:.2f},{q[1]:.2f}';continue
  h1=p.copy();h2=q.copy()
  if smooth[i]:
   t=q-pts[i-1];t/=max(1e-9,np.linalg.norm(t))
   h1=p+t*min(length/3,np.linalg.norm(p-pts[i-1])/3)
  else:h1=p+(q-p)/3
  if smooth[j]:
   t=pts[(j+1)%len(pts)]-p;t/=max(1e-9,np.linalg.norm(t))
   h2=q-t*min(length/3,np.linalg.norm(pts[(j+1)%len(pts)]-q)/3)
  else:h2=q-(q-p)/3
  d+=f'C{h1[0]:.2f},{h1[1]:.2f} {h2[0]:.2f},{h2[1]:.2f} {q[0]:.2f},{q[1]:.2f}'
 return d+'Z'
