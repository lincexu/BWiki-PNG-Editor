#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片名称解析模块
解析格式: role_角色拼音[2][_服饰拼音][#编号].png
"""

import re
import os


def parse_filename(filename):
    """
    解析文件名，提取角色拼音、是否有数字2标识、服饰拼音
    
    Args:
        filename: 文件名，如 "role_chenxinci2_xiaofu #3158.png"
    
    Returns:
        dict: 包含以下字段的字典
            - character_pinyin: 角色拼音
            - is_middle_school: 是否有数字2（True/False）
            - cloth_pinyin: 服饰拼音（可能为None）
            - success: 是否解析成功
            - error: 错误信息（解析失败时）
    """
    result = {
        "character_pinyin": None,
        "is_middle_school": False,
        "cloth_pinyin": None,
        "success": False,
        "error": None
    }
    
    if not filename:
        result["error"] = "文件名为空"
        return result
    
    # 移除 # 及后续内容（保留 .png 后缀）
    if '#' in filename:
        # 分离文件名主体和扩展名
        name_part, ext = os.path.splitext(filename)
        # 移除 # 及后续内容
        name_part = name_part.split('#')[0].strip()
        # 重新组合
        filename = name_part + ext
    
    # 匹配模式: role_角色拼音[2][_服饰拼音].png
    # 角色拼音: 小写字母
    # 数字2: 可选，表示中学
    # 服饰拼音: 可选，以下划线开头
    pattern = re.compile(r'^role_([a-z]+)(2)?(?:_([a-z]+))?\.png$', re.IGNORECASE)
    
    match = pattern.match(filename)
    
    if not match:
        result["error"] = f"文件名格式不符合要求: {filename}"
        return result
    
    # 提取各组
    character_pinyin = match.group(1)
    has_two = match.group(2)  # 可能是 "2" 或 None
    cloth_pinyin = match.group(3)  # 可能是服饰拼音或 None
    
    result["character_pinyin"] = character_pinyin.lower() if character_pinyin else None
    result["is_middle_school"] = has_two == "2"
    result["cloth_pinyin"] = cloth_pinyin.lower() if cloth_pinyin else None
    result["success"] = True
    
    return result


def get_learning_stage(is_middle_school):
    """
    根据是否有数字2返回学习阶段
    
    Args:
        is_middle_school: 是否有数字2标识
    
    Returns:
        str: "中学" 或 "小学"
    """
    return "中学" if is_middle_school else "小学"


if __name__ == "__main__":
    # 测试代码
    print("测试文件名解析模块...")
    
    test_cases = [
        "role_chenxinci2_xiaofu #3158.png",
        "role_qingya2.png",
        "role_xiaolei_baiqun.png",
        "role_xiaochun.png",
        "role_jiege2_majia #123.png",
        "invalid_file.png",
        "",
    ]
    
    for test in test_cases:
        print(f"\n输入: {test}")
        result = parse_filename(test)
        if result["success"]:
            print(f"  角色拼音: {result['character_pinyin']}")
            print(f"  中学标识: {result['is_middle_school']}")
            print(f"  学习阶段: {get_learning_stage(result['is_middle_school'])}")
            print(f"  服饰拼音: {result['cloth_pinyin']}")
        else:
            print(f"  错误: {result['error']}")
