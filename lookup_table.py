#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
对照表加载与查询模块
"""

import json
import os

# 全局缓存
_lookup_table = None


def load_lookup_table(filepath="对照表.json"):
    """
    加载对照表.json
    
    Args:
        filepath: 对照表文件路径，默认为"对照表.json"
    
    Returns:
        dict: 包含name和cloth两个字典的对照表
    """
    global _lookup_table
    
    if _lookup_table is not None:
        return _lookup_table
    
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"对照表文件不存在: {filepath}")
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            _lookup_table = json.load(f)
        return _lookup_table
    except json.JSONDecodeError as e:
        raise ValueError(f"对照表JSON格式错误: {e}")
    except Exception as e:
        raise RuntimeError(f"加载对照表失败: {e}")


def get_character_name(pinyin, filepath="对照表.json"):
    """
    根据拼音查询角色中文名
    
    Args:
        pinyin: 角色拼音
        filepath: 对照表文件路径
    
    Returns:
        str: 角色中文名，未找到返回None
    """
    if not pinyin:
        return None
    
    table = load_lookup_table(filepath)
    name_dict = table.get("name", {})
    
    return name_dict.get(pinyin.lower())


def get_cloth_name(pinyin, filepath="对照表.json"):
    """
    根据拼音查询服饰名，无匹配返回"常服"
    
    Args:
        pinyin: 服饰拼音
        filepath: 对照表文件路径
    
    Returns:
        str: 服饰中文名，无匹配返回"常服"
    """
    if not pinyin:
        return "常服"
    
    table = load_lookup_table(filepath)
    cloth_dict = table.get("cloth", {})
    
    return cloth_dict.get(pinyin.lower(), "常服")


def reload_lookup_table():
    """强制重新加载对照表"""
    global _lookup_table
    _lookup_table = None
    return load_lookup_table()


if __name__ == "__main__":
    # 测试代码
    print("测试对照表模块...")
    
    # 测试加载
    table = load_lookup_table()
    print(f"对照表加载成功: {len(table.get('name', {}))} 个角色, {len(table.get('cloth', {}))} 种服饰")
    
    # 测试角色查询
    print(f"chenxinci -> {get_character_name('chenxinci')}")
    print(f"qingya -> {get_character_name('qingya')}")
    print(f"unknown -> {get_character_name('unknown')}")
    
    # 测试服饰查询
    print(f"xiaofu -> {get_cloth_name('xiaofu')}")
    print(f"xiaofu -> {get_cloth_name('xiaofu')}")
    print(f"None -> {get_cloth_name(None)}")
    print(f"empty -> {get_cloth_name('')}")
    print(f"unknown -> {get_cloth_name('unknown')}")
