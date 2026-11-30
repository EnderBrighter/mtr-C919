from pathlib import Path
import zipfile
R=Path(__file__).resolve().parents[1]
# Rebuilding Blender can quantize smoothed normals a few units in the fifth
# decimal. Preserve the unrelated cabin OBJ byte-for-byte from the last ZIP.
with zipfile.ZipFile(R/'dist/C919-MTR4-1.20.4.zip') as z:
 p='assets/c919/models/cabin_cea164.obj';old=z.read(p);new=(R/p).read_bytes()
 assert [l for l in old.splitlines() if not l.startswith(b'vn ')]==[l for l in new.splitlines() if not l.startswith(b'vn ')]
 (R/p).write_bytes(old)
 for n in z.namelist():
  if n.startswith('assets/') and (n.endswith('.png') or '/cabin_' in n):assert z.read(n)==(R/n).read_bytes(),n
text='''
## 2026-11-28 机翼附件修复

商飞英文手册 PDF 第 43 页（02-03 第 7 页，图 3 / 表 5）明确列出 FAIRING1 内侧、FAIRING2 / FAIRING3 外侧三个襟翼滑轨整流罩。它们不是悬空的圆锥。本轮将每侧三件重做为前部屋面进入翼面厚度、后部伸出后缘并逐渐收尖的流线壳体。

同手册 PDF 第 99 页（02-10 第 5 页，图 6）说明左翼尖红灯、右翼尖绿灯、左右翼尖后缘各一个白色航行灯。彩色扇区是示意，不是灯具几何尺寸。灯改为沿实际翼尖表面贴合的灯座和小型透镜，并补充后缘白色航行灯。

旧版错误原因是附件的固定坐标没有跟随机翼的后掠、上反及厚度。此次只改整流罩及翼尖灯具，机翼主表面、贴图与客舱保持不变。六件整流罩共 18 个接触采样点、四个灯具的贴合检查见 `source/wing_attachment_checks.json`；`previews/wing_*.png` 为开启背面剔除的 Blender 预览，不是游戏内截图。

手册能确认用途、数量与大体位置，不能给出完整制造曲面、安装站位及灯具尺寸。目前整流罩长度、曲率、横向位置和翼尖灯座仍是三视图/照片近似。离地高度表随重量、重心与襟翼档位变化，不能选一行直接当作固定模型高度。修复后仍待游戏内复测。
'''
for name in ['README.md','REFERENCES.md']:
 p=R/name;p.write_text(p.read_text(encoding='utf8')+text,encoding='utf8')
p=R/'REFERENCES.md';p.write_text(p.read_text(encoding='utf8')+'\n来源：[商飞英文 ACAP](https://www.comac.cc/fujian/c919acap_en.pdf)。本地对应提取图为 `references/wing_manual_43.png`、`references/wing_manual_99.png`、`references/dimensions.png`。辅助摄影检索：[Yuezhi Huang，B-919A 翼梢，2024-03-12](https://commons.wikimedia.org/wiki/File:Winglet_on_China_Eastern_B-919A.jpg)，作者自行拍摄，CC BY-SA 4.0；未将其整张摄影图嵌入游戏贴图。\n',encoding='utf8')
p=R/'UNCERTAINTIES.md';p.write_text(p.read_text(encoding='utf8')+'\n机翼附件新增说明：每侧三个整流罩、左红右绿及后缘白灯有商飞手册依据；整流罩精确制造曲面、横向站位、灯具尺寸和灯座位置仍属近似。接触检查通过不等于修复后游戏内复测通过。\n',encoding='utf8')
print('Original PNGs and cabin OBJs preserved; wing notes added')
