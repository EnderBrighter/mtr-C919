"""Reconstruct an editable SVG from a verified C919 side photograph."""
import cv2,numpy as np,pathlib,json
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[1];B=R/'references/branding'
crop=Image.open(B/'comac_classic_photo.jpg').convert('RGB').crop((2010,860,2210,930));a=np.asarray(crop).astype(float)
mask=((a[:,:,0]>80)&(a[:,:,0]>a[:,:,1]*1.30)&(a[:,:,0]>a[:,:,2]*1.30)).astype('uint8')*255
ys,xs=np.where(mask);mask=mask[ys.min():ys.max()+1,xs.min():xs.max()+1]
mask=cv2.resize(mask,None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC);mask=cv2.GaussianBlur(mask,(7,7),1.5);mask=(mask>127).astype('uint8')*255
contours,hierarchy=cv2.findContours(mask,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
paths=[]
for contour in contours:
 if abs(cv2.contourArea(contour))<100:continue
 pts=cv2.approxPolyDP(contour,1.1,True)[:,0,:].tolist();paths.append('M'+' L'.join(f'{x},{y}' for x,y in pts)+' Z')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {mask.shape[1]} {mask.shape[0]}" width="{mask.shape[1]}" height="{mask.shape[0]}"><path fill="#bc2432" fill-rule="evenodd" d="'+ ' '.join(paths)+'"/></svg>'
# Fit smooth letter contours to the measured photo proportions. Keep the crop,
# but do not preserve the photograph's pixel stair-steps as vector geometry.
c='M280 0H64C28 0 0 28 0 64V232C0 268 28 296 64 296H280V244H74C60 244 52 236 52 222V74C52 60 60 52 74 52H280Z'
nine='M64 0H216C254 0 280 28 280 66V230C280 268 254 296 216 296H16V244H210C223 244 228 236 228 223V181H64C28 181 0 153 0 117V64C0 28 28 0 64 0Z M74 52C60 52 52 60 52 74V107C52 120 60 129 74 129H228V74C228 60 220 52 206 52Z'
one='M0 0H100V296H48V52H0Z'
svg='<svg xmlns="http://www.w3.org/2000/svg" width="1031" height="296" viewBox="0 0 1031 296"><g fill="#bc2432" fill-rule="evenodd"><path d="'+c+'"/><path transform="translate(305) scale(1.028571 1)" d="'+nine+'"/><path transform="translate(618)" d="'+one+'"/><path transform="translate(743) scale(1.028571 1)" d="'+nine+'"/></g></svg>'
(B/'c919_stencil_reconstructed.svg').write_text(svg,encoding='utf8');crop.save(B/'c919_stencil_photo_crop.png')
(B/'c919_stencil_provenance.json').write_text(json.dumps({'status':'Photo-derived reconstruction, not original manufacturer SVG','source':'https://www.honeywellaerospace.com/us/en/about-us/press-release/2017/05/innovative-honeywell-technologies-help-comacs-c919-soar','photo':'comac_classic_photo.jpg','crop_px':[2010,860,2210,930],'limitations':'Perspective, photograph resolution and reconstructed contour; no original stencil engineering file found'},indent=2),encoding='utf8')
print('Reconstructed stencil SVG:',len(paths),'contours')
