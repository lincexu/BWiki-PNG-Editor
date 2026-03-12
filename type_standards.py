#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
类型标准定义模块
定义各图片类型的标准尺寸
"""

import os

# 类型标准尺寸定义
TYPE_STANDARDS = {
    "头像": {
        "width": 450,
        "height": 450
    },
    "半身": {
        "width": 1000,
        "height": 1000
    },
    "立绘": {
        "width": 1152,
        "height": 2048
    }
}

# 标准高度列表（用于快速检测）
STANDARD_HEIGHTS = {450, 1000, 2048}


def get_standard_size(type_name):
    """
    根据类型名获取标准尺寸
    
    Args:
        type_name: 类型名（头像/半身/全身）
    
    Returns:
        tuple: (width, height)，未找到返回None
    """
    std = TYPE_STANDARDS.get(type_name)
    if std:
        return (std["width"], std["height"])
    return None


def get_standard_height(type_name):
    """
    根据类型名获取标准高度
    
    Args:
        type_name: 类型名（头像/半身/全身）
    
    Returns:
        int: 标准高度，未找到返回None
    """
    std = TYPE_STANDARDS.get(type_name)
    if std:
        return std["height"]
    return None


def get_standard_width(type_name):
    """
    根据类型名获取标准宽度
    
    Args:
        type_name: 类型名（头像/半身/全身）
    
    Returns:
        int: 标准宽度，未找到返回None
    """
    std = TYPE_STANDARDS.get(type_name)
    if std:
        return std["width"]
    return None


def detect_type_from_path(file_path):
    """
    从文件路径检测图片类型
    
    Args:
        file_path: 文件路径
    
    Returns:
        str: 类型名（头像/半身/全身），无法检测返回None
    """
    if not file_path:
        return None
    
    # 统一使用正斜杠进行路径分割
    path_parts = file_path.replace('\\', '/').split('/')
    
    # 遍历路径各部分，查找类型名
    for part in path_parts:
        if part in TYPE_STANDARDS:
            return part
    
    return None


def check_height_standard(height, type_name):
    """
    检查高度是否符合对应类型的标准高度
    
    Args:
        height: 图片高度
        type_name: 类型名
    
    Returns:
        bool: 是否符合标准
    """
    std_height = get_standard_height(type_name)
    if std_height is None:
        return False
    return height == std_height


def check_size_standard(width, height, type_name):
    """
    检查尺寸是否完全符合对应类型的标准尺寸
    
    Args:
        width: 图片宽度
        height: 图片高度
        type_name: 类型名
    
    Returns:
        bool: 是否符合标准
    """
    std_size = get_standard_size(type_name)
    if std_size is None:
        return False
    return width == std_size[0] and height == std_size[1]


if __name__ == "__main__":
    # 测试代码
    print("测试类型标准模块...")
    
    # 测试获取标准尺寸
    print(f"\n头像标准尺寸: {get_standard_size('头像')}")
    print(f"半身标准尺寸: {get_standard_size('半身')}")
    print(f"全身标准尺寸: {get_standard_size('全身')}")
    
    # 测试从路径检测类型
    test_paths = [
        "图片/头像/role_test.png",
        "图片/半身/role_test.png",
        "图片/全身/role_test.png",
        "图片/其他/role_test.png",
    ]
    
    print("\n路径类型检测:")
    for path in test_paths:
        type_name = detect_type_from_path(path)
        print(f"  {path} -> {type_name}")
    
    # 测试高度检测
    print("\n高度标准检测:")
    print(f"  头像高度450: {check_height_standard(450, '头像')}")
    print(f"  头像高度500: {check_height_standard(500, '头像')}")
    print(f"  半身高度1000: {check_height_standard(1000, '半身')}")
    print(f"  全身高度2048: {check_height_standard(2048, '全身')}")
    
    # 测试完整尺寸检测
    print("\n完整尺寸检测:")
    print(f"  头像450x450: {check_size_standard(450, 450, '头像')}")
    print(f"  头像400x450: {check_size_standard(400, 450, '头像')}")
    print(f"  半身1000x1000: {check_size_standard(1000, 1000, '半身')}")
