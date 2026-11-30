from pathlib import Path
R=Path(__file__).resolve().parents[1]
p=R/'README.md';s=p.read_text(encoding='utf-8-sig')
s=s.replace('18 个车辆条目','9 个车辆条目').replace('每个组合有自动条件起落架与固定放下两个版本。','每个组合只保留一个正常起落架条目。').replace('8 套方案/9 组合/18 条目','8 套方案/9 组合/9 条目')
s=s.replace('滑行/展示可选“固定起落架”。','不再额外提供“固定起落架”重复条目。')
s=s.replace('**未进行游戏内验收**：','**收到游戏内缺面反馈，修复后尚未完成游戏内复测**：')
s+='''\n## 2026-11-28 内外表面显示修复\n\n按用户游戏截图修复：内衬延伸覆盖机鼻、机尾；四扇门补内表面并保持原动画分组；机身和发动机开放曲面的面朝向改为明确指定；短舱、进气道、风扇叶片、玻璃等薄面补反向面，覆盖前视、侧视与后视的背面剔除问题。保留所有原贴图、座椅、行李架与外形尺寸。\n\n移除额外的 9 个“固定起落架”菜单条目，只保留 9 个正常条目。正在使用旧固定版本的车辆需改选对应正常版本。起落架显示条件沿用原先的车厂/开门条件，未改成高度检测。\n\n验证采用正面三角形射线检查及开启背面剔除的 Blender 多角度预览，记录为 `source/visibility_checks.json`、`previews/visibility_*.png`；这些不是游戏内修复后截图。\n'''
p.write_text(s,encoding='utf8')
p=R/'UNCERTAINTIES.md';s=p.read_text(encoding='utf-8-sig').replace('没有完成 Minecraft/MTR 内验收','收到用户 Minecraft/MTR 内部透空与发动机缺面截图，已针对网格修复，但没有完成修复后的游戏内复测').replace('因此另有固定放下版本。','已按用户意见移除固定放下重复条目。')
s+='\n本轮新增待确认项：内衬、门内面和发动机等薄面的正反向显示已做几何检查及背面剔除预览，仍须在用户实际 MTR/渲染环境中确认修复效果；门开启后的实际显示与移动同步也尚未游戏内复测。\n';p.write_text(s,encoding='utf8')
p=R/'REFERENCES.md';s=p.read_text(encoding='utf-8-sig').replace('固定放下版本用于弥补这一限制。','早期额外制作过固定放下版本，现按用户意见移除该重复菜单项。')
s+='\n## 用户实机显示反馈与修复\n\n2026-11-28 用户提供四张游戏截图：机舱门口及机首/机尾内侧透空、从侧方或后方看发动机缺面。该反馈是实际游戏现象依据，不是外形或涂装参考。修复采用延伸内衬、随门运动的内表面、确定开放曲面法线、为薄面补反向面；不改涂装和客舱家具。验证结果见 `source/visibility_checks.json`，游戏内最终效果仍需复测。\n';p.write_text(s,encoding='utf8')
print('Updated nine-entry count and visibility repair status')
