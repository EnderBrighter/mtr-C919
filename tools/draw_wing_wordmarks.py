"""Editable clean glyph outlines, selected against the archived upper-wing photos.

Font names are documented approximations, not an asserted COMAC paint stencil.
No font binaries or photo pixels are redistributed as the wing paint.
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
import xml.etree.ElementTree as ET
import copy
R=Path(__file__).resolve().parents[1];OUT=R/'references/branding/wing_vector';OUT.mkdir(exist_ok=True)
def draw(name,text,fontpath,tracking):
 font=TTFont(fontpath);glyphs=font.getGlyphSet();cmap=font.getBestCmap();upm=font['head'].unitsPerEm;x=0;paths=[]
 for char in text:
  glyph=glyphs[cmap[ord(char)]];pen=SVGPathPen(glyphs);glyph.draw(pen)
  paths.append('<path transform="translate(%s 0)" d="%s"/>'%(x,pen.getCommands()));x+=glyph.width+tracking*upm
 desc=font['hhea'].descent;asc=font['hhea'].ascent
 svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s"><title>%s; outline approximation for reference comparison</title><g fill="#11263d" transform="translate(0 %s) scale(1 -1)">%s</g></svg>'%(x-tracking*upm,asc-desc,text,asc,''.join(paths))
 (OUT/(name+'.svg')).write_text(svg,encoding='utf8')
# Reuse the very same six corporate glyph paths as the fuselage title. These
# are traditional characters; a generic SimHei substitute is not the wordmark.
original=ET.parse(R/'references/branding/cea_full.svg').getroot()
group=copy.deepcopy(next(g for g in original if g.get('id')=='g2'))
for node in group.iter():
 if node.get('fill') is not None:node.set('fill','#11263d')
svg=ET.Element('{http://www.w3.org/2000/svg}svg',{'viewBox':'150 0 321 59'})
ET.SubElement(svg,'{http://www.w3.org/2000/svg}title').text='中國東方航空 — same glyph outlines as cea_full.svg#g2 and the fuselage'
svg.append(group);ET.ElementTree(svg).write(OUT/'cea_wing_name.svg',encoding='utf-8',xml_declaration=True)
for suffix in ['A','X']:draw('registration_B919'+suffix,'B-919'+suffix,'C:/Windows/Fonts/arialbd.ttf',.045)
print('Wing Chinese uses the fuselage corporate glyph paths; registration uses Arial Bold approximation.')
