import fitz,re,pathlib
R=pathlib.Path('references/branding')
for n in ['cea_symbol','cca_full','csn_full']:
 s=(R/(n+'.svg')).read_text(encoding='utf8');styles=dict(re.findall(r'\.([\w-]+)\s*\{[^}]*fill:\s*([^; }]+)',s));
 for cls,col in styles.items():s=re.sub(r'class="'+re.escape(cls)+r'"',lambda m:'fill="'+col+'"',s)
 d=fitz.open(stream=s.encode(),filetype='svg');p=d[0];p.get_pixmap(matrix=fitz.Matrix(2400/p.rect.width,2400/p.rect.width),alpha=True).save(str(R/(n+'.png')))
