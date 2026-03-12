#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
输出管理模块
管理输出目录和文件名生成
"""

import os


# 输出目录配置
OUTPUT_DIRS = {
    "头像": "输出/头像",
    "半身": "输出/半身",
    "立绘": "输出/立绘",
}

# 非标准目录配置（按类型分类）
NONSTANDARD_DIRS = {
    "头像": "非标准/头像",
    "半身": "非标准/半身",
    "立绘": "非标准/立绘",
}


def ensure_output_dirs():
    """
    确保所有输出目录存在（包括非标准子目录）
    
    Returns:
        bool: 是否成功
    """
    try:
        # 创建标准输出目录
        for dir_path in OUTPUT_DIRS.values():
            os.makedirs(dir_path, exist_ok=True)
        
        # 创建非标准输出目录（按类型分类）
        for dir_path in NONSTANDARD_DIRS.values():
            os.makedirs(dir_path, exist_ok=True)
        
        return True
    except Exception as e:
        print(f"创建输出目录失败: {e}")
        return False


def generate_output_filename(character, stage, cloth, type_name):
    """
    生成输出文件名
    格式: 角色名+学习阶段+类型名+(服饰名).png
    
    Args:
        character: 角色中文名
        stage: 学习阶段（中学/小学）
        cloth: 服饰名
        type_name: 类型名（头像/半身/全身）
    
    Returns:
        str: 输出文件名
    """
    # 服饰名用括号括起来
    cloth_part = f"({cloth})" if cloth else "(常服)"
    
    # 组合文件名
    filename = f"{character}{stage}{type_name}{cloth_part}.png"
    
    return filename


def get_output_path(type_name, is_standard=True):
    """
    根据类型和标准性确定输出路径
    
    Args:
        type_name: 类型名（头像/半身/立绘）
        is_standard: 是否为标准高度图片
    
    Returns:
        str: 输出目录路径
    """
    if not is_standard:
        # 非标准文件按类型分类存放
        return NONSTANDARD_DIRS.get(type_name, "非标准")
    
    return OUTPUT_DIRS.get(type_name, "输出")


def get_full_output_path(type_name, filename, is_standard=True):
    """
    获取完整的输出文件路径
    
    Args:
        type_name: 类型名
        filename: 文件名
        is_standard: 是否为标准高度图片
    
    Returns:
        str: 完整输出路径
    """
    dir_path = get_output_path(type_name, is_standard)
    return os.path.join(dir_path, filename)


if __name__ == "__main__":
    # 测试代码
    print("测试输出管理模块...")
    
    # 测试创建目录
    print("\n测试创建输出目录:")
    result = ensure_output_dirs()
    print(f"  创建结果: {result}")
    
    # 测试文件名生成
    print("\n测试文件名生成:")
    test_cases = [
        ("陈心慈", "中学", "校服", "头像"),
        ("肖清雅", "中学", "常服", "半身"),
        ("薛诗蕾", "小学", "白裙", "全身"),
        ("程良", "小学", "", "头像"),
    ]
    
    for character, stage, cloth, type_name in test_cases:
        filename = generate_output_filename(character, stage, cloth, type_name)
        print(f"  {character},{stage},{cloth},{type_name} -> {filename}")
    
    # 测试路径获取
    print("\n测试输出路径:")
    print(f"  头像(标准) -> {get_output_path('头像', True)}")
    print(f"  半身(标准) -> {get_output_path('半身', True)}")
    print(f"  全身(标准) -> {get_output_path('全身', True)}")
    print(f"  非标准 -> {get_output_path('头像', False)}")
    
    # 测试完整路径
    print("\n测试完整输出路径:")
    filename = generate_output_filename("陈心慈", "中学", "校服", "头像")
    full_path = get_full_output_path("头像", filename, True)
    print(f"  {filename} -> {full_path}")
