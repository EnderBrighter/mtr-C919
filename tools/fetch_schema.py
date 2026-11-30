import requests,pathlib,json,zipfile
base='https://api.github.com/repos/Minecraft-Transit-Railway/Minecraft-Transit-Railway'
s=requests.Session();r=s.get(base+'/git/trees/master?recursive=1').json();pathlib.Path('references/github_tree.json').write_text(json.dumps(r),encoding='utf8')
paths=[x['path'] for x in r.get('tree',[]) if any(k in x['path'] for k in ['modelProperties','positionDefinitions','vehicleModel','partCondition'])];print('\n'.join(paths))
for x in r.get('tree',[]):
 p=x['path']
 if p.endswith('.json') and any(k.lower() in p.lower() for k in ['modelProperties','positionDefinitions','vehicleModel','partCondition']):
  t=s.get('https://raw.githubusercontent.com/Minecraft-Transit-Railway/Minecraft-Transit-Railway/master/'+p).text;pathlib.Path('references/'+p.rsplit('/',1)[-1]).write_text(t,encoding='utf8');print(p,t[:5000])
for name in ['DynamicVehicleModel','ModelPropertiesPart','ModelProperties','PartCondition','PositionDefinition']:
 p='fabric/src/main/java/org/mtr/mod/'+('render/' if name=='DynamicVehicleModel' else 'resource/')+name+'.java'
 t=s.get('https://raw.githubusercontent.com/Minecraft-Transit-Railway/Minecraft-Transit-Railway/master/'+p).text;pathlib.Path('references/'+name+'.java').write_text(t,encoding='utf8')
