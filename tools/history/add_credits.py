from pathlib import Path
for name in ['README.md','REFERENCES.md','UNCERTAINTIES.md']:
 p=Path(name);s=p.read_text(encoding='utf-8-sig');notice='> 非官方同人作品，与中国商飞及相关航空公司无关联；免费发布，仅供学习参考使用；如有侵权请联系发布者'
 if '**使用公开资料制作**' not in s:s=s.replace(notice,notice+'\n\n资料来源：**使用公开资料制作**。\n\n发布者指定制作署名：**GPT-6.1sol(High)接入Codex制作**。',1)
 p.write_text(s,encoding='utf8')
