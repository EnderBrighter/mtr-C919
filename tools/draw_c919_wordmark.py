"""Geometric redrawing. No bitmap tracing, skew, or italic transform."""
from pathlib import Path
import json,fitz,io
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1];B=R/'references/branding'
c='M320 0H64C28 0 0 28 0 64V232C0 268 28 296 64 296H320V256H64C49 256 40 247 40 232V64C40 49 49 40 64 40H320Z'
nine='M64 0H256C294 0 320 28 320 66V230C320 268 294 296 256 296H16V256H250C269 256 280 245 280 226V175H64C28 175 0 147 0 111V64C0 28 28 0 64 0Z M64 40C49 40 40 49 40 64V111C40 126 49 135 64 135H280V64C280 49 271 40 256 40Z'
one='M0 0H100V296H60V40H0Z'
svg='<svg xmlns="http://www.w3.org/2000/svg" width="1135" height="296" viewBox="0 0 1135 296"><g fill="#bc2432" fill-rule="evenodd"><path d="'+c+'"/><path transform="translate(345)" d="'+nine+'"/><path transform="translate(690)" d="'+one+'"/><path transform="translate(815)" d="'+nine+'"/></g></svg>'
(B/'c919_wordmark_redrawn.svg').write_text(svg,encoding='utf8')
meta={'method':'Geometric redraw with cubic Bezier corners; not a bitmap trace or manufacturer original','width':1135,'height':296,'baseline_y':296,'major_stroke_width':40,'glyph_x':[0,345,690,815],'glyph_skew_degrees':[0,0,0,0],'source_reference':'Honeywell official first-flight side photo, retained separately','limitations':'Optical approximation, not original brand engineering artwork'}
(B/'c919_wordmark_redrawn.json').write_text(json.dumps(meta,indent=2),encoding='utf8')
d=fitz.open(stream=svg.encode(),filetype='svg');pix=d[0].get_pixmap(alpha=True);im=Image.open(io.BytesIO(pix.tobytes('png')));board=Image.new('RGBA',(1231,400),'white');board.alpha_composite(im,(48,48));draw=ImageDraw.Draw(board);draw.line((24,344,1205,344),fill=(160,175,190),width=1);board.convert('RGB').save(R/'previews/c919_wordmark_redrawn.png')
print('Redrawn C919: four upright glyphs, shared baseline; photograph-calibrated wider glyphs and 40-unit strokes')
