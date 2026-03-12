#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
提取所有图片中的服饰拼音并生成对照表
"""

import os
import re
import json

def extract_cloth_pinyin(folder_path):
    """从文件夹中提取所有服饰拼音"""
    cloth_pinyins = set()
    
    # 匹配模式: role_角色拼音[2][_服饰拼音][#编号].png
    # 例如: role_chenxinci2_xiaofu #3158.png -> xiaofu
    pattern = re.compile(r'^role_[a-z]+(?:2)?(?:_([a-z]+))?.*?\.png$', re.IGNORECASE)
    
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.png'):
            match = pattern.match(filename)
            if match:
                cloth = match.group(1)
                if cloth:
                    cloth_pinyins.add(cloth.lower())
    
    return sorted(cloth_pinyins)

def generate_cloth_dict(cloth_pinyins, existing_cloth):
    """生成服饰对照表，保留已有的映射关系"""
    cloth_dict = existing_cloth.copy()
    
    # 已知的服饰映射（可以手动添加更多）
    known_mappings = {
        'xiaofu': '校服',
        'wutaiqun': '舞台裙',
        'baiqun': '白裙',
        'zhifu': '制服',
        'bianfu': '便服',
        'buliang': '不良',
        'kuojiao': '括角',
        'gewen': '格纹',
        'gufeng': '古风',
        'lianyi': '连衣裙',
        'bangqiu': '棒球服',
        'majia': '马甲',
        'nvpu': '女仆装',
        'dianjing': '电竞服',
        'maoyi': '毛衣',
        'saibo': '赛博朋克',
        'fengyi': '风衣',
        'hanfu': '汉服',
        'dongzhuang': '冬装',
        'senxi': '森系',
        'diaodai': '吊带裙',
        'shuishou': '水手服',
        'yundong': '运动服',
        'hudie': '蝴蝶装',
        'oufeng': '欧风',
        'yanjing': '眼镜装',
        'dayi': '大衣',
        'weijin': '围巾装',
        'xianglian': '项链装',
        'niuzai': '牛仔装',
        'weiyi': '卫衣',
    }
    
    for pinyin in cloth_pinyins:
        if pinyin not in cloth_dict:
            # 如果已知映射，使用已知映射
            if pinyin in known_mappings:
                cloth_dict[pinyin] = known_mappings[pinyin]
            else:
                # 未知服饰，标记为待填写
                cloth_dict[pinyin] = f"【待填写:{pinyin}】"
    
    return cloth_dict

def main():
    # 原始图片文件夹
    folder = "原始"
    
    if not os.path.isdir(folder):
        print(f"错误：文件夹 '{folder}' 不存在！")
        return
    
    # 提取所有服饰拼音
    cloth_pinyins = extract_cloth_pinyin(folder)
    print(f"发现 {len(cloth_pinyins)} 个服饰拼音:")
    for pinyin in cloth_pinyins:
        print(f"  - {pinyin}")
    
    # 加载现有对照表
    lookup_file = "对照表.json"
    existing_data = {"name": {}, "cloth": {}}
    
    if os.path.exists(lookup_file):
        try:
            with open(lookup_file, 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
            print(f"\n已加载现有对照表")
        except Exception as e:
            print(f"加载对照表出错: {e}")
    
    # 生成新的服饰对照表
    new_cloth_dict = generate_cloth_dict(cloth_pinyins, existing_data.get("cloth", {}))
    
    # 构建完整对照表
    lookup_table = {
        "name": existing_data.get("name", {}),
        "cloth": new_cloth_dict
    }
    
    # 保存到对照表.json
    with open(lookup_file, 'w', encoding='utf-8') as f:
        json.dump(lookup_table, f, ensure_ascii=False, indent=4)
    
    print(f"\n对照表已更新保存到: {lookup_file}")
    print("\n服饰对照表内容:")
    print(json.dumps(new_cloth_dict, ensure_ascii=False, indent=4))
    
    # 提示需要手动填写的项
    pending = [k for k, v in new_cloth_dict.items() if v.startswith("【待填写")]
    if pending:
        print(f"\n注意：以下 {len(pending)} 个服饰需要手动确认/修改:")
        for pinyin in pending:
            print(f"  - {pinyin}")

if __name__ == "__main__":
    main()
