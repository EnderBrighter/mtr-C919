from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]

def amend(name,old,new):
 p=R/name;s=p.read_text(encoding='utf8')
 assert old in s,(name,old[:70]);p.write_text(s.replace(old,new),encoding='utf8')

amend('tools/comparison_template.html','本轮新增机身文字：<b>无</b>。','本轮新增机身标记：<b>HNA／海航航空</b>（金鹏集团身份标记，照片可见）；另补已有的特殊 C919 字标。机翼增加 B-919A、B-919X 及“中国东方航空”的已拍到上翼面标记，不把其他飞机的机号套用。')
amend('tools/comparison_template.html','完整机号，识别具体飞机。不能只凭“919”推断所有同前缀机号都是同一机型。','这是两架不同的 C919 的完整机号，不表示两种外形。A、X 不能当成机型版本号；也不能仅凭任意机号的数字去猜机型。')
amend('tools/comparison_template.html','通常用于标准航程／延程配置。它们不是颜色名；本资源包也不据此模拟真实油量或航程。','标准航程／延程配置；商飞手册的基本外形尺寸相同，不能看到 ER 就把机身拉长。本包不模拟航程差异。')
insert='''<details open><summary>到底有几种机型？对建模有什么影响？</summary><p>按本包当前建模范围，标准航程 STD 和延程 ER 采用同一套基本外壳：长约 38.9 m、翼展 35.8 m、高 11.95 m；东航、国航、南航的机号和外皮不同，不等于要按每个字母做一套新机身。本包是 1 套基本型外壳＋4 套客舱布局。</p><p>另有真正改变外形的<strong>缩短机身高原型</strong>。<a href="https://www.comac.cc/xwzx/gsxw/202607/29/t20260729_7405781.shtml" target="_blank" rel="noopener">商飞 2026-07-29 报道</a>确认它已首飞，不能只换本包涂装冒充。该短机身未制作；加长等发展项目也没有当成已完成模型。试飞机探头、测试设备等局部差别仍需按具体飞机另核对。</p></details>
<details><summary>翼面、前轮门短号和座套，怎样看？</summary><p>“57X”是 B-657X 的末三位，写在前起落架舱门上用于近距离识别，不是机型号。上翼面、下翼面、左右翼与翼尖分别观察：B-919A 两张上翼面照片已分别显示机号和航司名称，不能镜像同一份文字。其他未见翼面不按猜测补齐。</p><p>法规文本也有版本差别：<a href="https://www.caac.gov.cn/XXGK/XXGK/MHGZ/202208/t20220815_214953.html" target="_blank" rel="noopener">2022 年第二次修订</a>的固定翼标记要求已改为机身两侧或尾翼两侧及机翼下表面。它不证明每架上翼面细节相同。</p><p>外部涂装不决定客舱。B-919X 一张拍到浅灰椅背壳，另一张拍到蓝色座椅正面，两者并不矛盾；头枕巾是另一件可更换物，光线也影响照片颜色。电视机、广告及驾驶舱按用户要求不还原。</p></details>
<details><summary>用户提供的三个网站，图片是否能证明实机存在？</summary><p><a href="https://www.planespotters.net/photo/search?tag=C919&amp;source=sitesearch" target="_blank" rel="noopener">Planespotters</a>：用于查找有摄影者、机号、时间地点的实拍；要逐张核对照片 ID。STD／ER 等数据库字段曾出现互相冲突的检索结果，不能替代商飞手册。部分详情和分页访问失败，未声称下载全站或看完所有页。</p><p><a href="https://cmcp.variflight.com/cases/painted-aircraft/?style=gallery&amp;from=all" target="_blank" rel="noopener">飞常准彩绘图鉴</a>：页面说明为历史示例快照、非实时查询。已读取公开 HTML 工具包，找到 B-658W“大美湾区”和 B-919A“全球首架”条目；它是检索线索，不能当作实时在运营证明。</p><p><a href="https://planeslate.com/liveries" target="_blank" rel="noopener">PlaneSlate</a>：当前公开素材目录中的 C919 为国航绘图和通用绘图。网站允许提交 AI 辅助绘图，属于显示设备素材库，不是原厂涂装图或独立实拍证据。未采用其图片作本包贴图。</p></details>
'''
amend('tools/comparison_template.html','<details open><summary>你链接的对话，为什么比本包列得多？</summary>',insert+'<details open><summary>你链接的对话，为什么比本包列得多？</summary>')

amend('README.md','共 **8 套外部方案、9 个涂装/内饰组合、9 个车辆条目**。','共 **8 套外部方案（含 1 套明显未完成的 DEMO）、9 个涂装/内饰组合、9 个车辆条目**。')
amend('README.md','| 南航大美湾区 [DEMO] | B-658W | 南航三舱；主要图案重绘，未取得原始彩绘矢量稿 |','| 南航大美湾区 [DEMO] | B-658W | 南航三舱；外皮布局仍明显偏离实机，不列为完成复刻 |')
amend('README.md','| 金鹏待交付照片版 | 依据公开红橙黄实机近照；交付与机号不强行下结论 |','| 金鹏待交付照片版 | B-002G 总装照片参照；未把遮蔽膜画成正式腰线，不保证交付状态 |')
amend('README.md','## 内容','## 对照与参考\n\n[打开离线 HTML 对照页](comparison/c919-comparison.html) · [全部参考资料](REFERENCES.md) · [新增 21 张摄影参考及用途](references/PHOTOGRAPHS.md) · [不确定项](UNCERTAINTIES.md)\n\n## 内容')

ref=R/'REFERENCES.md';s=ref.read_text(encoding='utf8')
s=s.replace('商飞快线缺已归档可靠全机照片时也留空，不用试飞图顶替。','商飞快线原先缺图时留空；本轮已补 B-658M 对应实拍，并依据实拍纠正原先含推测的白尾布局。')
s=s.replace('南航腰线从等高直条改为机鼻下收、后机身回升收尖的连续轮廓，保留深蓝主带、金线、细蓝线的层次。','南航腰线按实拍改为机鼻下收、后端收束；本轮纠正了错误上扬延伸至尾锥的轮廓，补齐亮蓝、金、深蓝、金、亮蓝的主要层次。不同机号的后端截断不能视作完全一致。')
s=s.replace('## 主要','## 主要',1)
extra='''
## 2026-11-28 高清照片与涂装复核（最新）

新增照片全部见 [摄影参考清单](references/PHOTOGRAPHS.md) 与 [逐图 JSON](references/user/planespotters_sources.json)：21 张原图，含作者、原链接、用途、像素尺寸、SHA256、拍摄日期／地点及上传日期缺失状态。上面两个链接以本工程根目录为基准；文件本身在 `references/` 内。原图来自用户本轮明确提供的附件，保留全部水印；此前要求“不用额外保存”的五张对照截图没有另存。驾驶舱两张仅归档，不用于新增驾驶舱制作。电视、屏幕内容和广告明确排除。

### 三个补充网站的使用边界

| 来源 | 本轮实际检查 | 用法／局限 |
|---|---|---|
| [Planespotters C919 检索](https://www.planespotters.net/photo/search?tag=C919&source=sitesearch) | 按机号与照片 ID 检索；对应 6 张详情索引字段已读，图库和部分分页/详情失败 | 用于实拍出处、日期和状态。照片页日期不同于上传日期，不能按作者＋机号猜具体照片。图多不代表涂装种类多；未声称逐页提取全部照片。 |
| [飞常准彩绘机图鉴](https://cmcp.variflight.com/cases/painted-aircraft/?style=gallery&from=all) | 已读取页面及公开下载的 HTML 工具包；快照有 B-658W“大美湾区号”、B-919A“全球首架C919”条目 | 页面明确是历史示例、非实时查询。仅作线索，不作为实时运营或照片真伪鉴定。 |
| [PlaneSlate 涂装素材库](https://planeslate.com/liveries)及[来源说明](https://planeslate.com/credits) | 已读其公开 `livery-gallery` 目录；C919 为 CCA 国航和 generic 两项素材 | 绘制的显示设备素材，允许 AI 辅助创作；不是实拍，也不是原厂喷绘图。没有复制这些素材到本包，不能拿它增加实机涂装数量。 |

本地核对存档：`references/web/site_audit/`。其中 PlaneSlate API JSON 和飞常准 HTML ZIP 是公开目录／示例快照，只用于检索与判断来源性质；未执行下载示例中的脚本。标准涂装、特殊标语、注册号、拍摄时期及制造遮蔽状态分别核对。

### 本轮改动及对应来源

- 东航尾标：依据最初 B-919A 实拍纠正左右方向；机身中英文标题按窗口间距放大、重排。未把航司名称当广告删除。B-919A 的 [1703521](https://www.planespotters.net/photo/1703521/b-919a-china-eastern-airlines-comac-c919-100std)、[1663156](https://www.planespotters.net/photo/1663156/b-919a-china-eastern-airlines-comac-c919-100std) 分别支持两侧上翼面的机号／航司文字；未把 B-919F 或 B-658U 编号直接套给本包。
- 南航：[1988563／Rane](https://www.planespotters.net/photo/1988563/b-658n-china-southern-airlines-comac-c919-100std)、[1750866／WENG](https://www.planespotters.net/photo/1750866/b-657x-china-southern-airlines-comac-c919-100std) 及原 B-919J 图用于蓝金层次、机鼻收束、木棉花大小和字标比例。已将尾徽从 2.25 m 参考宽度改至 2.90 m，仍属照片估算；不能把 B-658N 后端布局当成 B-919J 的测量原稿。没有原厂油漆色卡或喷绘工程尺寸。
- 商飞首飞：仍以 [霍尼韦尔首飞报道](https://www.honeywellaerospace.com/us/en/about-us/press-release/2017/05/innovative-honeywell-technologies-help-comacs-c919-soar) 中 B-001A 为主；标题、标志、红 C919 放大，注册号改为蓝色背景上的白字，左右两面可读。新增 B-001F 图片仅为同家族旁证，不换用其机号、探头或试飞构件。
- 商飞快线：新增 [湖北日报客户端 2025-12-01 转载民航事儿的 B-658M 照片](https://news.hubeidaily.net/mobile/c_4847982.html)，图片原址 `https://hbrbapp.hubeidaily.net/07e37153-adc9-4a14-a8a6-642dcdf765a3`，保存 `references/branding/comac_express_reference.jpg`。相片拍摄日期未核实，不能把新闻发布日期填作拍摄日。确认绿尾 C919、蓝后机身、酒红标题，纠正旧版白尾推测；具体内饰仍不明。
- 金鹏：以用户提供的 [1885879／zspdliu](https://www.planespotters.net/photo/1885879/b-002g-suparna-airlines-comac-c919-100er)、[1866398／Palpa Wang](https://www.planespotters.net/photo/1866398/b-002g-suparna-airlines-comac-c919-100er) 两侧高清图为主要标识依据。旧版错误把临时橙色窗膜当作正式宽腰线，本轮去除；遮挡区不能确认时以白底近似。HNA／海航航空字体轮廓取自 [金鹏官网](https://www.yzr.com.cn/) 页脚公开标志 `/_next/static/media/symbol.0c80a8e9.png`；只用实机可见标记，不加“旗下企业”。特殊 C919 以独立贝塞尔 SVG 重绘，非普通商飞圆角 C919，也非官方原文件；未见和遮住的曲线仍不保证精确。
- 国航经济舱：以 B-919X [1680959](https://www.planespotters.net/photo/1680959/b-919x-air-china-comac-c919-100er) 正面、[1689967](https://www.planespotters.net/photo/1689967/b-919x-air-china-comac-c919-100er) 背面区分蓝面料与浅灰背壳，纠正经济舱面料配色。不能根据环境紫色灯光把塑料壳直接做成紫色；公务舱不凭经济舱照片改色。

新增机身字样为 **HNA／海航航空**（照片可见的集团身份标记，不是新增广告口号）；恢复的是各机本有的 C919 标识与 B-001A 注册号。另补有实拍的 B-919A、B-919X 上翼面编号及“中国东方航空”。没有新增活动／商业广告词，没有制作电视与驾驶舱。机翼尚未看到的上／下表面、翼尖徽标的完整两面覆盖及前轮门短号尚未全部制作，不能称全部已完成。

### 机型与编号：建模范围

STD／ER 是基本型的航程配置，商飞手册尺寸均约 38.9×35.8×11.95 m；本包共用 1 套基本型外壳，另有 4 套客舱。B-919A／B-919X／B-919J 是不同飞机的登记号，不表示三种几何型号。[商飞 2026-07-29 高原型首飞报道](https://www.comac.cc/xwzx/gsxw/202607/29/t20260729_7405781.shtml) 确认高原型在基本型上缩短机身，确实需要另外建模；本包没有制作该短机身，也没有凭新闻自行填入未经核实尺寸或把加长发展项目说成成品。

[民航局 2022 年第二次修订文本](https://www.caac.gov.cn/XXGK/XXGK/MHGZ/202208/t20220815_214953.html) 修改了翼面登记标志位置要求。原文档引用的 2022 年 1 月版本仍可说明 B 与登记标志含义，但不应据其旧版“右上／左下”要求认定每架现役机的上翼面布局。机翼以具体实拍为准。“57X”对应照片飞机 B-657X 末三位，前轮门短号不是新机型。
'''
# Correct local links to be relative to REFERENCES.md at the project root.
s+='\n'+extra;ref.write_text(s,encoding='utf8')

p=R/'UNCERTAINTIES.md';s=p.read_text(encoding='utf8')
s=s.replace('商飞 C919 字标为照片描线','商飞 C919 字标为参考照片的几何重绘')
s+='''

## 最新补充：高清照片复核后仍不能确认的内容

- 21 张新摄影参考中，仅 6 张读到精确对应照片 ID 的日期／地点；其他日期地点和本轮所有上传日期仍未核实。图库相似记录不充当某个照片 ID 的证据。没有完成全站分页提取。
- 商飞快线现已有相应实拍，原白尾布局已纠正；后机身界线、标题尺寸和全部左右细部仍是照片近似，内饰未确认。
- 金鹏两张高清图可对应 B-002G 总装状态，但不证明实际交付。橙膜已经排除；膜下区域和特殊 C919 的全部曲线未被完全看清，手绘 SVG 仍近似。照片版不声称还原“撤去遮蔽膜之后的全部状态”。
- 东航与国航只补明确拍到的上翼面文字；不是把每个航司每架机、左右上下、翼尖两面的全部标记都做完。未确认面不凭对称猜测。前轮门短号尚未全部加入。
- 国航经济舱正面蓝面料与浅灰背壳已区分；面料细纹、头枕巾变更、各时期实际座套、所有光照条件下的颜色仍不保证一致。相同外部涂装不证明内饰配置相同。
- 用户明确排除电视、广告、驾驶舱复刻；这属于有意省略，不是“资料不存在”。驾驶舱照片仅归档。
- 本包只有基本型外壳；缩短高原型需要新网格，尚未制作，不包含推测的加长机身。
'''
p.write_text(s,encoding='utf8')
print('Updated comparison explanations, references and limitations.')
