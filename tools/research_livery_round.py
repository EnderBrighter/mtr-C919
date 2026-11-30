from pathlib import Path
import requests,json,shutil
R=Path(__file__).resolve().parents[1];U=R/'references/user/2026-11-28_livery';U.mkdir(parents=True,exist_ok=True)
ids=['6001a1bc-25c7-4e05-bab7-0b885e3f07db','dd0443ce-86b0-4adb-a3a0-c3a34d0e946c','a0018d9f-ba3a-4e9c-908b-f13b3a3ae651','61fc8e04-6ef9-48a3-9c6c-f892695fa433','37d407ca-7b9a-4843-b631-004ce18d5c10','19c056a2-912f-4981-8195-e3eff6f39acb']
rows=[]
for i,k in enumerate(ids,1):
 p=Path('C:/Users/ADMINI~1/AppData/Local/Temp')/('codex-clipboard-'+k+'.png');name=f'{i:02d}_'+('game_feedback' if i<=2 else 'video_reference')+'.png';shutil.copy2(p,U/name)
 rows.append({'file':name,'original_path':str(p),'role':'Current resource-pack game feedback; not real-aircraft reference' if i<=2 else 'User supplied video screenshot','visible_time':{3:'01:33',4:'00:02',5:'00:11'}.get(i),'identification':{1:'door/bin overlap',2:'current COMAC C919 stencil feedback',3:'C919 livery reference',4:'A350-900, not C919',5:'A350-900, not C919',6:'A350-900 marking visible, not C919'}.get(i)})
sources={}
for bvid in ['BV1ausGzwEgA','BV1D5nyzVEJY']:
 url='https://www.bilibili.com/video/'+bvid+'/'
 try:
  response=requests.get('https://api.bilibili.com/x/web-interface/view',params={'bvid':bvid},headers={'User-Agent':'Mozilla/5.0'},timeout=25);response.raise_for_status();data=response.json();(U/(bvid+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8');sources[bvid]={'url':url,'api_code':data.get('code'),'title':data.get('data',{}).get('title'),'owner':data.get('data',{}).get('owner')}
 except Exception as e:sources[bvid]={'url':url,'fetch_error':str(e),'access':'No bypass attempted; user screenshots remain source evidence'}
(U/'sources.json').write_text(json.dumps({'screenshots':rows,'videos':sources,'mapping_note':'Screenshots to videos must be identified by displayed titles/metadata, not assumed solely from link order'},ensure_ascii=False,indent=2),encoding='utf8')
downloads={'c919_logo_commons.png':'https://upload.wikimedia.org/wikipedia/commons/c/c6/Logo_Comac_C919.png','comac_science.pdf':'https://samc.comac.cc/update/xwzx/kw/hc/kp.pdf'}
for name,url in downloads.items():
 response=requests.get(url,headers={'User-Agent':'C919 reference research'},timeout=40);response.raise_for_status();(R/'references/branding'/name).write_bytes(response.content)
(R/'references/branding/round_sources.json').write_text(json.dumps(downloads,indent=2),encoding='utf8')
print('Saved six original screenshots, video metadata/access results, and two logo research files')
