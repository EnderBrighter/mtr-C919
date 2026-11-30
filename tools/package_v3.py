import json,pathlib,uuid,ast,math
from vehicle_descriptions import description_for
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[1]
def write(p,d):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
write(pathlib.Path('pack.mcmeta'),{'pack':{'pack_format':22,'supported_formats':{'min_inclusive':6,'max_inclusive':46},'description':'COMAC C919 / MTR 4.0.5 / 8 liveries + distinct cabins'}})
write(pathlib.Path('assets/c919/properties/positions.json'),{'positionDefinitions':[{'name':'main','positions':[{}]}]})
def part(names,stage='EXTERIOR',**kw):return dict({'names':names,'positionDefinitions':['main'],'condition':'NORMAL','renderStage':stage,'type':'NORMAL'},**kw)
parts=[part(['exterior']),part(['glass'],'ALWAYS_ON_LIGHT'),part(['lights'],'ALWAYS_ON_LIGHT'),part(['beacon'],'ALWAYS_ON_LIGHT',flashOnTime=500,flashOffTime=1000)]
# OBJ loading rotates 180 degrees about X, preserving X and reversing Z.
# Open outboard and forward, as COMAC RSOI 13-12-41 specifies. PLUG_SLOW is
# still a translation approximation (no handle, lift or parallelogram linkage).
# ACAP 02-07 gives a 0.52 m outboard envelope, and longitudinal envelopes
# of 1.86/1.81 m for 0.98/0.83 m front/aft doors. Use 0.88/0.98 m forward
# translation as an approximation; these are not a recovered linkage trajectory.
# PLUG_SLOW adds 0.05 pixels to the X multiplier, so subtract that here.
for side,sign in [('left',-1),('right',1)]:
 for end,forward in [('front',.88),('aft',.98)]:parts.append(part(['door_'+side+'_'+end],doorXMultiplier=sign*(.52*16-.05),doorZMultiplier=-forward*16,doorAnimationType='PLUG_SLOW'))
for gear in ['auto']:
 pp=parts+([part(['gear'])] if gear=='down' else [part(['gear'],condition=c) for c in ['AT_DEPOT','DOORS_OPENED']])
 write(pathlib.Path('assets/c919/properties/'+gear+'.json'),{'modelYOffset':0,'parts':pp})
write(pathlib.Path('assets/c919/properties/cabin.json'),{'modelYOffset':0,'parts':[part(['interior'],'INTERIOR'),part(['cabin_lights'],'ALWAYS_ON_LIGHT')]})
b={'meta':{'format_version':'4.0','model_format':'free','box_uv':True},'name':'C919 logical deck / boarding zones','model_identifier':'c919_collision','resolution':{'width':16,'height':16},'elements':[],'outliner':[],'textures':[]}
def cube(name,frm,to):
 uid=str(uuid.uuid5(uuid.NAMESPACE_URL,'c919/'+name));b['elements'].append({'name':name,'type':'cube','uuid':uid,'from':[v*16 for v in frm],'to':[v*16 for v in to],'origin':[0,0,0],'rotation':[0,0,0],'box_uv':True,'uv_offset':[0,0],'faces':{k:{'uv':[0,0,1,1],'texture':0} for k in ['north','south','east','west','up','down']}});b['outliner'].append({'name':name,'uuid':str(uuid.uuid5(uuid.NAMESPACE_URL,'c919/group/'+name)),'origin':[0,0,0],'rotation':[0,0,0],'children':[uid]})
tree=ast.parse((R/'tools/build_c919.py').read_text(encoding='utf-8-sig'));profile=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='profile' for t in n.targets))
def width(st):
 for a,bp in zip(profile,profile[1:]):
  if a[0]<=st<=bp[0]:
   t=(st-a[0])/(bp[0]-a[0]);rx,rz,cz=[a[i]+(bp[i]-a[i])*t for i in [1,2,3]];return rx*math.sqrt(max(0,1-((3.45-cz)/rz)**2))-.08
DECK_BOTTOM=3.30
DECK_TOP=3.45
floor_sections=[]
for i in range(29):
 st=4.65+i*28.4/29;en=4.65+(i+1)*28.4/29;half=min(width(st),width(en));cube('floor_'+str(i),[-half,DECK_BOTTOM,st-19.45],[half,DECK_TOP,en-19.45])
 floor_sections.append((st,en,half))
# MTR DOORWAY boxes are walkable threshold slabs, not full-height door volumes.
# VehicleRidingMovement clamps feet to maxY (also the brush's red outline).
# A 5.50 m top lifts passengers above the 3.45 m deck, then loses floor contact.
# Match the deck top; MTR's 0.75 m vertical tolerance accepts a 3-block platform.
for st,label in [(4.65,'front'),(31.05,'aft')]:
 # The aft cabin tapers: a fixed 1.65 m inner edge leaves a gap to its deck.
 # Overlap every deck section touched by this threshold, including rounding.
 inner=min(1.65,min(half for start,end,half in floor_sections if start<st+1 and end>st)-.10)
 for side in [-1,1]:
  lo,hi=sorted([side*inner,side*2.14]);cube('doorway_'+label+str(side),(lo,DECK_BOTTOM,st-19.45),(hi,DECK_TOP,st+1-19.45))
write(pathlib.Path('assets/c919/models/collision.bbmodel'),b)
write(pathlib.Path('assets/c919/properties/collision.json'),{'modelYOffset':0,'parts':[{'names':[x['name'] for x in b['outliner'] if x['name'].startswith('floor')],'positionDefinitions':['main'],'type':'FLOOR'},{'names':[x['name'] for x in b['outliner'] if x['name'].startswith('doorway')],'positionDefinitions':['main'],'type':'DOORWAY'}]})
Image.new('RGBA',(16,16),(255,255,255,0)).save(R/'assets/c919/models/invisible.png')
cat=json.loads((R/'source/livery_catalog.json').read_text(encoding='utf8'));vehicles=[]
for v in cat:
 key=v['id'];cfg=v['cabin'];actual={'generic164':'cea164','unverified':'cea164'}.get(cfg,cfg);seats=158 if cfg=='cca158' else 0 if cfg=='test' else 164
 note=description_for(key)
 for gear in ['auto']:
  common={'textureResource':'c919:models/'+key+'.png','positionDefinitionsResource':'c919:properties/positions.json','flipTextureV':True}
  models=[dict(common,modelResource='c919:models/c919.obj',modelPropertiesResource='c919:properties/'+gear+'.json'),dict(common,modelResource='c919:models/cabin_'+actual+'.obj',modelPropertiesResource='c919:properties/cabin.json'),dict(common,modelResource='c919:models/collision.bbmodel',textureResource='c919:models/invisible.png',modelPropertiesResource='c919:properties/collision.json',flipTextureV=False)]
  vehicles.append({'id':'c919_'+key+('_gear_down' if gear=='down' else ''),'name':'C919 | '+v['name']+(' '+v['registration'] if v['registration'] else '')+(' | 固定起落架' if gear=='down' else ''),'color':'008FC9' if key.startswith('csn') else '8DC41E' if key.startswith('comac') else 'CC1932' if key=='cca' else '153B75','transportMode':'AIRPLANE','length':38.9,'width':3.96,'bogie1Position':-14.17,'bogie2Position':-.7015,'couplingPadding1':0,'couplingPadding2':0,'hasGangway1':False,'hasGangway2':False,'hasBarrier1':False,'hasBarrier2':False,'description':note,'tags':['family:C919','brand:'+v['name'],'cabin:'+cfg,'gear:'+gear],'models':models,'bogie1Models':[],'bogie2Models':[]})
write(pathlib.Path('assets/mtr/mtr_custom_resources.json'),{'vehicles':vehicles})
im=Image.open(R/'previews/c919_cea.png').convert('RGB');thumb=Image.new('RGB',(256,256),(31,42,59));tile=im.crop((230,120,1300,870));tile.thumbnail((256,256));thumb.paste(tile,((256-tile.width)//2,(256-tile.height)//2));thumb.save(R/'pack.png')
print('Pack config: 8 external schemes, 8 combinations, 8 vehicles, 4 cabin geometries, 29 deck sections, 4 doorways')
