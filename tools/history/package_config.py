import json,pathlib,uuid,zipfile,hashlib
from PIL import Image,ImageDraw,ImageFont
R=pathlib.Path(__file__).resolve().parents[1]
def write(p,d):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
write(pathlib.Path('pack.mcmeta'),{'pack':{'pack_format':22,'description':'COMAC C919 | MTR 4.0.5 | 7 liveries / 1:1 scale'}})
write(pathlib.Path('assets/c919/properties/positions.json'),{'positionDefinitions':[{'name':'main','positions':[{}]}]})
parts=[{'names':['exterior'],'renderStage':'EXTERIOR'}, {'names':['interior'],'renderStage':'INTERIOR'},{'names':['glass'],'renderStage':'INTERIOR_TRANSLUCENT'}, {'names':['lights'],'renderStage':'ALWAYS_ON_LIGHT'}, {'names':['beacon'],'renderStage':'ALWAYS_ON_LIGHT','flashOnTime':500,'flashOffTime':1000}]
for n,m in [(side+'_'+end,m) for side,m in [('door_left',6),('door_right',-6)] for end in ['front','aft']]:parts.append({'names':[n],'renderStage':'EXTERIOR','doorXMultiplier':m,'doorZMultiplier':16,'doorAnimationType':'PLUG_SLOW'})
for gear in ['auto','down']:
 pp=parts+([{'names':['gear'],'renderStage':'EXTERIOR'}] if gear=='down' else [{'names':['gear'],'renderStage':'EXTERIOR','condition':c} for c in ['AT_DEPOT','DOORS_OPENED']])
 write(pathlib.Path('assets/c919/properties/'+gear+'.json'),{'modelYOffset':0,'parts':[dict({'positionDefinitions':['main'],'type':'NORMAL','condition':'NORMAL'},**p) for p in pp]})
# MTR needs Blockbench elements for collision; OBJ FLOOR parts are ignored.
b={'meta':{'format_version':'4.0','model_format':'free','box_uv':True},'name':'C919 invisible floors and doorways','model_identifier':'c919_collision','resolution':{'width':16,'height':16},'elements':[],'outliner':[],'textures':[]}
def cube(name,frm,to):
 uid=str(uuid.uuid5(uuid.NAMESPACE_URL,'c919/'+name));b['elements'].append({'name':name,'type':'cube','uuid':uid,'from':[v*16 for v in frm],'to':[v*16 for v in to],'origin':[0,0,0],'rotation':[0,0,0],'box_uv':True,'uv_offset':[0,0],'faces':{k:{'uv':[0,0,1,1],'texture':0} for k in ['north','south','east','west','up','down']}});b['outliner'].append({'name':name,'uuid':str(uuid.uuid5(uuid.NAMESPACE_URL,'c919/group/'+name)),'origin':[0,0,0],'rotation':[0,0,0],'children':[uid]})
cube('floor',[-1.72,3.30,-14.8],[1.72,3.45,13.0])
for st,label in [(4.65,'front'),(31.05,'aft')]:
 for side in [-1,1]:
  lo,hi=sorted([side*1.65,side*2.14]);cube('doorway_'+label+str(side),(lo,3.45,st-19.45),(hi,5.50,st+1-19.45))
write(pathlib.Path('assets/c919/models/collision.bbmodel'),b)
write(pathlib.Path('assets/c919/properties/collision.json'),{'modelYOffset':0,'parts':[{'names':['floor'],'positionDefinitions':['main'],'type':'FLOOR'},{'names':[x['name'] for x in b['outliner'] if x['name'].startswith('doorway')],'positionDefinitions':['main'],'type':'DOORWAY'}]})
Image.new('RGBA',(16,16),(255,255,255,0)).save(R/'assets/c919/models/invisible.png')
variants=[('cea','东方航空 B-919A','China Eastern','003B71'),('cca','中国国际航空 B-919X','Air China','CC1932'),('csn','南方航空 B-919J','China Southern','008FC9'),('comac','商飞经典试飞 B-001F','COMAC classic','8DC41E'),('comac_white','商飞白色试飞 B-001J','COMAC white','8DC41E'),('csn_gba','南航大美湾区〔简化参考〕','China Southern GBA - simplified','20B3CF'),('yangtze','金鹏航空〔简化参考 / 交付未核实〕','Yangtze - reference','CF5B23')]
vehicles=[]
for key,cn,en,col in variants:
 for gear in ['auto','down']:
  vehicles.append({'id':'c919_'+key+('_gear_down' if gear=='down' else ''),'name':'C919 | '+cn+(' | 起落架固定放下' if gear=='down' else ''),'color':col,'transportMode':'AIRPLANE','length':38.9,'width':3.96,'bogie1Position':-14.17,'bogie2Position':-.70,'couplingPadding1':0,'couplingPadding2':0,'hasGangway1':False,'hasGangway2':False,'hasBarrier1':False,'hasBarrier2':False,'description':'COMAC C919 / 38.90 × 35.80 × 11.95 m / '+('起落架固定放下。' if gear=='down' else '车厂/开门显示起落架；关门运行隐藏，与747包相同的原生条件。')+'共用164座近似客舱；并非各航司客舱逐架复制。','tags':['family:C919','brand:'+en,'C919','gear:'+gear],'models':[{'modelResource':'c919:models/c919.obj','textureResource':'c919:models/'+key+'.png','modelPropertiesResource':'c919:properties/'+gear+'.json','positionDefinitionsResource':'c919:properties/positions.json','flipTextureV':True},{'modelResource':'c919:models/collision.bbmodel','textureResource':'c919:models/invisible.png','modelPropertiesResource':'c919:properties/collision.json','positionDefinitionsResource':'c919:properties/positions.json','flipTextureV':False}],'bogie1Models':[],'bogie2Models':[]})
write(pathlib.Path('assets/mtr/mtr_custom_resources.json'),{'vehicles':vehicles})
img=Image.open(R/'previews/c919_cea.png');thumb=Image.new('RGB',(256,256),(31,42,59));tile=img.crop((230,120,1300,870));tile.thumbnail((256,256));thumb.paste(tile,((256-tile.width)//2,(256-tile.height)//2));thumb.save(R/'pack.png')
write(pathlib.Path('source/liveries.json'),[{'id':k,'name':cn,'english':en,'color':col} for k,cn,en,col in variants])
print('14 MTR airplane entries written; collision helper generated')
