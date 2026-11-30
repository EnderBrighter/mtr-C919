"""Archive user-authorized originals and record independently checked metadata.
No image enhancement, watermark removal, or transfer of dates between photo IDs.
"""
from pathlib import Path
from PIL import Image
import json,hashlib,shutil
R=Path(__file__).resolve().parents[1];D=R/'references/user'
# uuid, photo ID, registration, watermark author, use, archive only
rows=[
('2d0f5363-bfb6-4361-92e5-5b1e8d50475d',1996482,'B-658W','ZSWZSteven','大美湾区所示侧前部、尾部与底色分区',False),
('591bed43-0875-43ff-a7b2-e32b4d7721fb',1991059,'B-658W','Jacobjun','大美湾区另一视角、翼下与机腹可见部分',False),
('3e4bdabf-5a4b-4b87-83ae-6b62f038c913',1988563,'B-658N','Rane','标准南航亮蓝／金／深蓝腰线、尾徽比例；不是B-919J同一架',False),
('4f3a2b4c-5853-4769-9a6d-230d0a309497',1977109,'B-658W','Yaxaii','大美湾区所示侧完整布局、桥梁和后机身图案',False),
('f8d8cd5c-e264-434d-843e-96420ddacbd9',1959801,'B-657X','Jack Li','历史传祺广告状态证据；按用户要求不制作广告',True),
('fb74fb50-643d-4897-84fd-680c1d028c67',1885879,'B-002G','zspdliu','金鹏总装遮蔽状态、HNA及特殊C919字标；橙色覆盖物不是正式腰线',False),
('03463d20-9c34-4222-85ab-39920411364d',1874236,'B-658U','PVG.Alaska','东航上翼面编号和翼尖标志；不将此编号套给B-919A',False),
('2000d192-d749-4a8d-ad39-1240838e7396',1866398,'B-002G','Palpa Wang','金鹏另一侧特殊字标和HNA；被遮挡区域不视为已核实',False),
('5180e71f-ce0b-4050-bbc2-63ed46cd8c03',1756330,'B-919X','Leo','国航照片所示上翼面编号、线条与翼尖标志',False),
('f75c28d1-b973-4ae9-babe-a63c2e780aa9',1750866,'B-657X','WENG','南航机鼻腰线层次、C919字标、前起落架门57X短号',False),
('4bb23b38-1b12-4ffa-8c63-8d421e0cf4b1',1750692,'B-919F','Leo','东航俯拍：两侧上翼面文字不同；仅作B-919A旁证',False),
('cd7dba0b-aec9-44e6-a45f-1bf9dbc6ec25',1699219,'B-657J','CAN-CSN','南航所示上翼面、翼尖标志与整流罩；不直接替代B-919J',False),
('6dc0b782-c14e-447b-b7eb-9dff9d6f86ed',1703521,'B-919A','Hanwudi','东航本包对应机号上翼面编号及翼尖标志',False),
('723e9d4d-3c9c-433d-887b-b0393c6cf782',1697284,'B-919C','Mehrad Watson','东航经济舱座椅背面、行李架和侧壁；电视及广告排除',False),
('ab9368ea-eb69-4398-87aa-25be5951b226',1689967,'B-919X','Nanjo_Rippile','国航经济舱浅灰椅背壳与灯光；不把灯光色当面料色',False),
('2bb7384d-b4f7-43a9-8c4c-a9014ad350e8',1686925,'B-657J','Mehrad Watson','南航经济舱浅灰椅背、蓝色包边与行李架',False),
('b0557d95-9d16-4415-80fa-d362061e999f',1680959,'B-919X','Nanjo_Rippile','国航经济舱正面蓝色面料、深蓝头枕巾；与背面外壳分开',False),
('a1072d68-efa9-48a1-8920-68a3c6395442',1663156,'B-919A','Andrei Makul','东航本包对应机号另一侧上翼面航空公司名称及翼尖标志',False),
('f2c11516-8349-4e41-8588-5d40ff1dbf26',1636069,'B-919H','MINXUAN ZHANG','驾驶舱资料仅归档；用户明确不还原驾驶舱',True),
('0ac49409-923c-474a-883f-cb32b17e0dbc',1633364,'B-001F','AGUIJUN','商飞同家族不同试飞机旁证；不将B-001F当B-001A原图',False),
('681827f6-5f0f-4cad-bd07-a4679ff40252',1610689,'B-919G','MINXUAN ZHANG','驾驶舱资料仅归档；用户明确不还原驾驶舱',True),
]
# Exact photo-ID search results exposed these page fields. Missing fields remain
# null; a similar author/registration in a gallery is insufficient identification.
checked={1991059:('2026-09-11','Guangzhou Baiyun (CAN / ZGGG)','00026'),1988563:('2026-09-11','Beijing Daxing (PKX / ZBAD)','00024'),1977109:('2026-08-08','Guangzhou Baiyun (CAN / ZGGG)','00026'),1959801:('2026-06-24','Guangzhou Baiyun (CAN / ZGGG)','00022'),1866398:('2025-12-31','Shanghai Pudong (PVG / ZSPD)','00036'),1750692:('2025-03-29','Shanghai Hongqiao (SHA / ZSSS)','00011')}
checked.update({1680959:('2024-10-29','In Flight, China','00019'),1689967:('2024-10-29','In Flight','00019'),1663156:('2024-09-15','In Flight; remark: TFU-SHA, over NKG','00007')})
catalog=[]
for uuid,pid,reg,author,purpose,archive_only in rows:
 slug='air-china' if reg=='B-919X' else 'suparna-airlines' if reg=='B-002G' else 'comac' if reg=='B-001F' else 'china-southern-airlines' if reg in ['B-658W','B-658N','B-657X','B-657J'] else 'china-eastern-airlines'
 variant='100er' if slug in ['air-china','suparna-airlines','comac'] else '100std'
 url=f'https://www.planespotters.net/photo/{pid}/{reg.lower()}-{slug}-comac-c919-{variant}'
 dest=D/(reg+'_Planespotters_'+str(pid)+'_'+author.replace(' ','')+'.jpg')
 if not dest.exists():shutil.copy2(Path('C:/Users/ADMINI~1/AppData/Local/Temp')/('codex-clipboard-'+uuid+'.jpg'),dest)
 date,airport,serial=checked.get(pid,(None,None,None))
 catalog.append(dict(photo_id=pid,registration=reg,photographer=author,url=url,file=dest.relative_to(R).as_posix(),pixel_size=list(Image.open(dest).size),sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),photo_date=date,airport=airport,serial=serial,uploaded_date=None,metadata_status='照片ID详情索引字段已读取' if pid in checked else '图片和水印已读；对应详情页日期地点未核实',purpose=purpose,archive_only=archive_only,rights='摄影作者保留权利；用户提供原图，保留全部水印；未取得再发布许可'))
(D/'planespotters_sources.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2),encoding='utf8')
lines=['# 新增摄影参考与来源清单','','核对日期：2026-11-28。所有原图保留水印。此清单由 `tools/index_reference_photos.py` 生成；SHA256、像素尺寸和缺失字段见 [JSON](user/planespotters_sources.json)。','','拍摄日期和上传日期分别记录。没有精确对应照片 ID 的页面证据，就不从其他照片、同名作者或机号图库借用日期。本轮上传日期均未核实。不能因为网站有图片就断言已经交付，也不把图鉴绘图当实拍。','','| 照片／摄影者 | 机号 | 拍摄日期／地点 | 用途与边界 | 本地原图 |','|---|---|---|---|---|']
for x in catalog:
 lines.append(f"| [{x['photo_id']} · {x['photographer']}]({x['url']}) | {x['registration']} | {x['photo_date'] or '未核实'}；{x['airport'] or '未核实'} | {x['purpose']} | [原图]({x['file'].replace('references/','',1)}) |")
lines+=['','## 重要区分','','- 1996482 的作者、机号与图中水印一致；图库另有 ZSWZSteven、B-658W、2026-08-19 温州的记录，但详情页未读取，不将该图库记录直接认定为本照片的拍摄日期。','- B-658N、B-657X、B-657J 和 B-919J 是不同飞机。可比较共用设计，但不能无说明地换用机号、腰线后端或客舱代际。','- B-002G 总装照片上的橙色窗、门和传感器覆盖物为临时遮蔽，不作为正常商业涂装。公开照片不能证明实际交付和全部被遮区域的颜色。','- 机翼按所示上／下翼面分别核对；未见的一侧不镜像补成已确认。B-919A 两张图可分别支持上翼面机号与航空公司名称。','- 客舱照片中的座椅正面、塑料背壳、可更换头枕巾和环境灯光分开观察。相同外部涂装不证明内饰一直相同。','- 用户排除电视机、广告和驾驶舱复刻；驾驶舱照片仅归档，不据此扩展制作范围。','- 参考照片著作权属于摄影者；本地归档及出处记录不等于获得再发布授权。']
supplement=R/'references/user/sina_B001F_source.json'
if supplement.exists():
 x=json.loads(supplement.read_text(encoding='utf8'))
 lines+=['','## 新浪／FATIII 补充机翼照片','',
  f"- [来源页面]({x['source_page']})；页面署名 FATIII，发布时间 {x['page_published']}。",
  f"- [用户提供的原图]({x['file'].replace('references/','',1)})；保留 @FATIII 水印；图床原址和 Bing 代理链接见 [元数据 JSON](user/sina_B001F_source.json)。",
  '- 图中为 B-001F；拍摄日期、地点及原始拍摄署名未独立核实。文章讨论南航座位布局，不代表配图就是南航飞机。',
  '- 用于翼面近白观感、面板轮廓和两侧上翼面标记不同的旁证；不是 B-001A、B-001J 或 B-658M 标记的直接证据。']
(R/'references/PHOTOGRAPHS.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
print('Archived and indexed',len(catalog),'photographs; exact dated metadata:',len(checked))
