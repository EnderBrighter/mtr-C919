"""Short vehicle-menu descriptions: seat counts and material limitations only."""

DESCRIPTIONS = {
    'cea': '164座。',
    'cca': '158座。',
    'csn': '164座。',
    'comac': '0个乘客座位；测试设备舱示意。',
    'comac_white': '164座；内饰为交付型布局近似。',
    'comac_express': '164座；内饰未确认，暂用通用布局。',
    'csn_gba': '164座；彩绘尚未完全复刻，内饰按南航三舱近似。',
    'yangtze': '164座；涂装尚未完全复刻，内饰未确认。',
}

def description_for(key):
    return DESCRIPTIONS[key]
