from pathlib import Path
p=Path('tools/package_config.py');s=p.read_text(encoding='utf8')
s=s.replace("for gear in ['down','up']:","for gear in ['auto','down']:")
s=s.replace("pp=parts+([{'names':['gear'],'renderStage':'EXTERIOR'}] if gear=='down' else [])", "pp=parts+([{'names':['gear'],'renderStage':'EXTERIOR'}] if gear=='down' else [{'names':['gear'],'renderStage':'EXTERIOR','condition':c} for c in ['AT_DEPOT','DOORS_OPENED']])")
s=s.replace("dict(p,positionDefinitions=['main'],type='NORMAL',condition='NORMAL')", "dict({'positionDefinitions':['main'],'type':'NORMAL','condition':'NORMAL'},**p)")
s=s.replace("('_clean' if gear=='up' else '')", "('_gear_down' if gear=='down' else '')")
s=s.replace("(' | 净空飞行外观' if gear=='up' else '')", "(' | 起落架固定放下' if gear=='down' else '')")
s=s.replace("('起落架隐藏，须与正常版本人工切换。' if gear=='up' else '起落架放下。')", "('起落架固定放下。' if gear=='down' else '车厂/开门显示起落架；关门运行隐藏，与747包相同的原生条件。')")
p.write_text(s,encoding='utf8')
