from pathlib import Path
notice='非官方同人作品，与中国商飞及相关航空公司无关联；免费发布，仅供学习参考使用；如有侵权请联系发布者'
p=Path('REFERENCES.md');s=p.read_text(encoding='utf-8-sig');lines=s.splitlines();lines[1:1]=['','> '+notice,''];p.write_text('\n'.join(lines)+'\n',encoding='utf8')
Path('README.md').write_text('# COMAC C919 · Minecraft Transit Railway 追加包\n\n> '+notice+'\n\n目标环境：Minecraft Java 1.20.4 / Fabric / MTR 4.0.5。当前仍在完成贴图与分客舱版本的核对，最终状态见下文验证记录。\n\n全部参考资料、实机涂装与内饰区别、资料可信度和疑点见 [REFERENCES.md](REFERENCES.md)。\n',encoding='utf8')
