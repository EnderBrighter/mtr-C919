from pathlib import Path
from PIL import Image
import base64,io,json,html
R=Path(__file__).resolve().parents[1];OUT=R/'comparison';OUT.mkdir(exist_ok=True)
def pic(path,caption,url='',crop=None):
 p=R/path;im=Image.open(p).convert('RGB')
 if crop:im=im.crop(crop)
 im.thumbnail((1500,1000));b=io.BytesIO();im.save(b,format='JPEG',quality=89)
 return {'src':'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode(),'caption':caption,'url':url,'file':path,'derivative':'裁切展示，原图保留' if crop else '完整画面按比例显示'}
U='references/user/';B='references/branding/';P='previews/'
ceaurl='https://www.xinhuanet.com/politics/2023-05/28/c_1129650925.htm'
ccaurl='https://www.comac.cc/xwzx/gsxw/202408/28/t20240828_7391353.shtml'
csnurl='https://www.csairgroup.cn/cn/xwzx55/nhxw6/2024090209391061713/0/index.html'
firsturl='https://www.most.gov.cn/ztzl/zdzx/mtjj/202205/t20220517_6806.html'
classicurl='https://www.honeywellaerospace.com/us/en/about-us/press-release/2017/05/innovative-honeywell-technologies-help-comacs-c919-soar'
gbafolder=U+'2026-11-28_livery/'
refs={
 'cea':[pic(U+'01_eastern.png','用户最初提供的东航实机图；可见 B-919A。原摄影作者未确认。',crop=(0,0,558,320))],
 'cca':[pic(U+'03_airlines.png','用户提供拼图中的国航实机（裁切）；原摄影作者未确认。',crop=(0,0,565,325))],
 'csn':[pic(U+'03_airlines.png','用户提供拼图中的南航标准涂装实机（裁切）；原摄影作者未确认。',crop=(565,0,1131,325))],
 'comac':[pic(B+'comac_classic_photo.jpg','霍尼韦尔首飞报道配图：B-001A 经典蓝绿涂装。',classicurl),pic(B+'c919_stencil_photo_crop.png','从同一官方侧照裁下的红色 C919；保留照片形状作字标比例参考。',classicurl)],
 'comac_white':[pic(U+'02_comac.png','用户提供的商飞拼图：右侧为白身绿尾状态；不能用左侧蓝绿试飞版代替右侧。',crop=(565,0,1122,320)),pic('references/comparison/b001j_may2022.jpg','2022-05-14 B-001J 首次飞行；科技部转载新华网，受访单位供图。此时是白尾配商飞标志，与本包绿尾阶段不同。',firsturl)],
 'comac_express':[pic(B+'comac_express_reference.jpg','B-658M 商飞快线：民航事儿供图、湖北日报客户端转载；有水印，拍摄日期未核实。','https://news.hubeidaily.net/mobile/c_4847982.html')],
 'csn_gba':[pic(gbafolder+'03_video_reference.png','C919“大美湾区”：Nalighte 视频约 01:33 截帧，用户提供。保留原画面与水印。','https://www.bilibili.com/video/BV1ausGzwEgA/'),pic('references/web/gba_0.jpg','广东省港澳办首航报道关联图片；新闻页与下载原址已归档。','https://www.gdhmo.gov.cn/xwzx/hzjl/shfz/content/mpost_101609.html')],
 'yangtze':[pic(B+'suparna_c919_photo.jpg','金鹏 C919 红橙黄实机近照转载；不能据此保证已交付或机号、内饰。','https://www.airparts.cn/Hk_NewsView.aspx?News_Id=1259&Type_id=1&lm=18'),pic(B+'suparna_c919_photo2.jpg','第二份总装/待交付阶段照片；原摄影署名以转载页标示为准。','https://airparts.cn/Hk_NewsView.aspx?News_Id=1319&Type_id=1&lm=18')]
}
photographs=json.loads((R/'references/user/planespotters_sources.json').read_text(encoding='utf8'))
byid={x['photo_id']:x for x in photographs}
def ps_photo(pid):
 x=byid[pid];date=x['photo_date'] or '日期未核实';place=x['airport'] or '地点未核实'
 return pic(x['file'],f"{x['registration']} · {x['photographer']} · {date} · {place}。{x['purpose']}。原图由用户提供，保留水印。",x['url'])
refs['cea'] += [ps_photo(i) for i in [1703521,1663156,1750692,1874236,1697284]]
refs['cca'] += [ps_photo(i) for i in [1756330,1680959,1689967]]
refs['cca'] += [pic(B+'cca_title_xinhua_20240829.jpg','国航B-919X：新华网陈延特摄，2024-08-29报道。用于核对前部AIR CHINA、后部中国国际航空公司及应急门位置。','https://www3.xinhuanet.com/digital/20240829/c643164aebd64578888313017cc18601/c.html'),pic(B+'cca_right_yicai.jpg','B-919X另一侧实拍：第一财经2024-09-10报道配图；原摄影作者未核实。核对两侧均为英文在前、中文在后。','https://www.yicaiglobal.com/news/air-chinas-first-c919-completes-maiden-commercial-flight')]
refs['csn'] += [ps_photo(i) for i in [1988563,1750866,1699219,1686925]]
refs['csn_gba']=[ps_photo(i) for i in [1996482,1977109,1991059]]+refs['csn_gba']
refs['yangtze']=[ps_photo(i) for i in [1885879,1866398]]+refs['yangtze']
refs['comac'] += [ps_photo(1633364)]
sina=R/'references/user/sina_B001F_source.json'
if sina.exists():
 s=json.loads(sina.read_text(encoding='utf8'))
 refs['comac'].append(pic(s['file'],'B-001F 俯拍：翼面近白、红色中国商飞与另一侧机号。新浪页面署名 FATIII，2024-06-26 发表；拍摄日期地点未核实。仅作同家族旁证，不当作 B-001A 同机照片。',s['source_page']))
catalog=json.loads((R/'source/livery_catalog.json').read_text(encoding='utf8'))
info={
 'cea':('东航日常外观；本包用 B-919A 机号，但按你的要求省略了“全球首架”纪念印章。','别的对话把带印章的 B-919A 单列；本包主动省略印章，所以不会与那张纪念版照片完全相同。','164 座：8 公务＋156 经济。',ceaurl),
 'cca':('国航标准外观：红凤凰、五星红旗和蓝色线条。','C919 是机型；B-919X 才是这架飞机的机号。它与东航、南航不是同一架换壳的实机。','158 座：8 公务＋150 经济。',ccaurl),
 'csn':('南航日常外观：蓝尾、红木棉花、蓝金腰线、机头下方红色 C919。','腰线已按机鼻与机尾收束调整，仍是照片近似。不能用 A350 的腰线或全机比例来校准 C919。','164 座：8 公务＋18 明珠经济＋138 经济。',csnurl),
 'comac':('商飞早期经典试飞外观：绿尾、白色斜向 C919、大块蓝色斜带。','这里代表 B-001A 首飞机。B-001C、B-001D 等虽然也可能是同家族图案，探头和试飞设备不一定相同。','测试仪器舱示意，不装普通航司座椅。',classicurl),
 'comac_white':('商飞白机身＋绿尾的交付前阶段，代表编号 B-001J。','B-001J 在不同时间有白尾、绿尾等阶段。另一个对话拆开统计；当前包只做绿尾这一阶段，不代表 2022-05-14 白尾状态。','采用量产交付型客舱近似，不能据外皮断定当时全部内装。','https://www.jetphotos.com/photo/10716798'),
 'comac_express':('商飞快线 B-658M：绿尾斜向 C919、蓝色后机身、酒红商飞标志与标题。','此前白尾布局含推测，已经纠正；右侧现在有对应快线实拍，不再用空白参考或别的试飞机顶替。精确喷绘尺寸及内饰仍未取得原厂资料。','内饰未独立核实，暂用通用 164 座。','https://news.hubeidaily.net/mobile/c_4847982.html'),
 'csn_gba':('大美湾区：清晰标准字、字号字距及桥梁人物位置返修；仍为 DEMO。','停用照片描摹文字。以第1扇普通舷窗起编号：中文对应第1—7窗区域，英文对应第10—16窗并在应急门前收尾。小桥塔前移至第15窗，桥面降低；粉色娃娃前移至第32窗、白色娃娃至第41—42窗下方，并抬高。附窗位编号与人物位置对照，活动字样和人物造型仍有近似。','沿用南航三舱；该机具体座椅代际尚未独立证实。','https://www.gdhmo.gov.cn/xwzx/hzjl/shfz/content/mpost_101609.html'),
 'yangtze':('金鹏：中文按官网运输条款中较大平面标志拟合，英文使用干净字体轮廓；仍为 DEMO。','英文长度由9.10米收至5.55米，范围9.80—15.35米；中文前移至6.30—9.55米。HNA／海航航空整组下移0.18米，与驾驶舱窗拉开。特殊C919保留照片拟合轮廓；遮蔽区域仍为近似。','没有可靠内舱资料，暂用通用 164 座。','https://www.yzr.com.cn/')
}
items=[]
for c in catalog:
 k=c['id'];what,diff,cabin,url=info[k];renders=[pic(P+'compare_side_'+k+'.png','本包当前模型正侧渲染（Blender，非游戏截图）；客舱使用该组合对应场景。')]
 reverse=pic(P+'compare_reverse_'+k+'.png','本包另一侧正视渲染，机头朝右；左右侧图案可能不同，不对实机照片做镜像。')
 renders=([reverse]+renders) if k in ['csn','comac','csn_gba'] else (renders+[reverse])
 if k=='comac':renders += [pic(P+'stencil_tail_right.png','本包右侧尾翼字标近景：字标与白线共用方向。'),pic(P+'stencil_tail_left.png','本包左侧尾翼字标近景。')]
 if k=='cea':renders.append(pic(P+'gear_corrected.png','本轮六轮起落架校正，直接渲染实际导出 OBJ；主胎直径／宽 1.1684／0.4318 m，同组轮心距 0.9271 m。'))
 if k=='csn_gba':renders.append(pic(P+'gba_demo_before_side.png','改前 DEMO 备份，仅用于前后比较；不是当前版本。'))
 if k=='csn_gba':renders.append(pic(P+'title_window_alignment.png','本轮编号窗位核对：原始实拍与当前模型，黄框标出应急门。'))
 if k=='csn_gba':renders.append(pic(P+'mascot_position_alignment.png','后段人物位置核对：实拍与模型，粉色对应第32窗，白色对应第41—42窗。'))
 if k=='csn_gba':renders.append(pic(P+'lettering_csn_gba_reverse.png','本轮前部细节：三朵木棉分别用曲线路径重画，补入桥间船形图案；白鹭长翼朝机头，标题遮罩重叠为零。'))
 if k=='csn_gba':renders.append(pic(P+'rear_waves_low_csn_gba.png','娃娃下方浪线修订：深蓝弧面、浅色浪脊及下层起伏线重新绘制；低视角检查曲面效果。'))
 if k=='csn_gba':renders.append(pic(P+'rear_wave_revision.png','实拍、修改前及修改后浪线近景对照；摄影原图仍保留在参考目录。'))
 if k in ['csn_gba','yangtze']:renders.append(pic(P+'lettering_'+k+'.png','当前文字近景：清晰字形及门窗相对位置，Blender 渲染。'))
 if k in ['cea','cca','csn','comac','comac_white','comac_express']:
  renders.append(pic(P+'title_windows_'+k+'.png','本轮中英文字窗位校准：参考照片与模型均标出普通舷窗序号，应急门以黄框定位。照片透视和小图分辨率仍带来估读误差。'))
  renders.append(pic(P+'titles_'+k+'_left.png','当前左侧文字近景：字号、间距、基线及位置已按该方案单独校准。'))
  renders.append(pic(P+'titles_'+k+'_right.png','当前另一侧文字近景；字形使用清晰矢量或字体轮廓。'))
 if k=='cca':renders.append(pic(P+'titles_cca_aft_right.png','国航后部八字公司名：中国国际航空公司；两侧均位于应急门组之后，正常阅读。'))
 if k=='comac_white':renders.append(pic(P+'registration_comac_white.png','B-001J 机号颜色修正为红色；当前贴图渲染。'))
 if k=='yangtze':renders.append(pic(P+'suparna_edge_comparison.png','中文与特殊C919边缘清理：左旧右新，同倍率；英文两侧像素对比不变。'))
 if k=='cca':renders.append(pic(P+'flag_corrected.png','本项目国旗检查渲染；不是实机照片。'))
 if k in ['cea','cca']:
  renders.append(pic(P+'wing_markings_'+k+'.png','本包导出 OBJ 上视检查：开启背面剔除；翼面文字采用固定米制字号，不随翼弦收窄缩放。'))
  renders.append(pic(P+'wing_markings_'+k+'_below.png','同一导出 OBJ 的下视检查：这批上翼面文字不会穿显到下表面；未确认翼面不镜像补齐。'))
  renders.append(pic(P+'wing_markings_'+k+'_detail.png','导出 OBJ 翼面文字近景：东航中文为与机身同源的繁体标准字；固定实际字高、自然字形比例；这是离线检查，仍需游戏内重载复测。'))
 if k in ['cea','cca','csn']:renders.append(pic(P+'c919_cabin_'+c['cabin']+'.png','本包对应客舱几何与配色近似；椅背外壳、正面面料分开观察，不含广告和电视。'))
 if k in ['csn']:renders.append(pic(P+'csn_belt.png','南航腰线专项检查渲染；此图为交付配色。'))
 items.append(dict(id=k,name=c['name'],reg=c['registration'] or '未绑定可靠机号',status='DEMO' if k in ['csn_gba','yangtze'] else '包内近似制作',what=what,difference=diff,cabin=cabin,url=url,renders=renders,photos=refs[k],inpack=True))
def extra(id,name,reg,what,diff,photos,url):
 items.append(dict(id=id,name=name,reg=reg,status='未制作／仅参考',what=what,difference=diff,cabin='不凭涂装推断内饰。',url=url,renders=[],photos=photos,inpack=False))
extra('cea_first','东航“全球首架”纪念标识','B-919A','在东航标准外观上增加中国印与英文纪念标识。','你此前要求不放纪念宣传字样，本包因此省略；该对话单独计数的是带标识版本。',refs['cea'],ceaurl)
extra('cea_red','东航“闪耀中国红”活动贴纸','B-658E 等；B-657T 对应状态需另核对','在标准涂装上增加央视新闻相关活动标识，并非把全机涂成红色。','当前按你的要求省略活动贴纸。对话中的搜索词不足以确认每张图和机号均匹配。',[pic(B+'cea_red_photo.jpg','央视 2025-03-30 报道关联实机图。','https://news.cctv.cn/2025/03/30/ARTIITHkadQdzBC9JoM3OLLe250330.shtml'),pic(B+'cea_red_detail.jpg','同一央视报道关联近景。','https://news.cctv.cn/2025/03/30/ARTIITHkadQdzBC9JoM3OLLe250330.shtml')],'https://news.cctv.cn/2025/03/30/ARTIITHkadQdzBC9JoM3OLLe250330.shtml')
extra('gac','南航广汽传祺历史广告彩绘','B-657X','一架曾喷涂商业广告的 C919。','按你要求不制作广告。照片1959801标注拍摄2026-06-24，仍见广告状态；退涂确切日期未证实，不能用其他日期的标准涂装照片反推。',[ps_photo(1959801),pic(B+'gac_photo.jpg','广汽传祺彩绘摄影转载图，来源路径已保存；非原厂喷绘稿。','https://www.thepaper.cn/newsDetail_forward_30331586'),pic(B+'gac_photo2.jpg','同组广告彩绘细节图。','https://www.thepaper.cn/newsDetail_forward_30331586')],'https://xzphotos.net/gallery/hot-news-info.php?id=290')
extra('white_early','B-001J 早期白尾状态','B-001J · 2022-05-14','白机身、白尾并带商飞标志；不是完全没有标识。','科技部转载的商飞供图可确认白尾。当前绿尾版本与其不是同一时间的外观；两者机号相同也会看起来不同。',[refs['comac_white'][1]],firsturl)
extra('primer','试飞机底漆状态','106 架机 · 2019-12-27；其他试飞机分开核对','制造或试飞过程中的绿色/黄色底漆外观，不能当成航司正式彩绘。','该对话把 104/106 与 105 底漆外观分成两项；此处只展示有日期的 106 架机官方供图，不凭关键词替其他飞机确定配色。',[pic('references/comparison/prototype106_dec2019.jpg','2019-12-27 106 架机首飞现场，商飞供图、科技部转载。','https://www.most.gov.cn/ztzl/zdzx/tpxw/201912/t20191231_6489.html')],'https://www.most.gov.cn/ztzl/zdzx/tpxw/201912/t20191231_6489.html')
data=json.dumps(items,ensure_ascii=False).replace('<','\\u003c')
template=(R/'tools/comparison_template.html').read_text(encoding='utf8')
target=OUT/'c919-comparison.html';target.write_text(template.replace('__DATA__',data),encoding='utf8')
(OUT/'catalog.json').write_text(json.dumps([{k:v for k,v in item.items() if k not in ['renders','photos']} for item in items],ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'html':str(target),'bytes':target.stat().st_size,'comparison_entries':len(items),'pack_combinations':len(catalog),'images':sum(len(x['photos'])+len(x['renders']) for x in items),'portable':'All displayed images embedded'},ensure_ascii=False))
