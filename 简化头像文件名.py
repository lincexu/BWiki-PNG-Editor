#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化头像文件名
将 "xxx中学头像(常服).png" 格式简化为 "xxx.png"
"""

import os
import re


def simplify_filename(filename):
    """
    简化文件名
    将 "角色名中学头像(服饰).png" 简化为 "角色名.png"
    
    Args:
        filename: 原文件名
    
    Returns:
        str: 简化后的文件名，如果不匹配格式则返回原文件名
    """
    # 匹配模式: 角色名+学习阶段+头像+(服饰).png
    # 例如: 陈心慈中学头像(校服).png -> 陈心慈.png
    pattern = re.compile(r'^(.+?)(?:小学|中学)头像\([^)]+\)\.png$')
    
    match = pattern.match(filename)
    if match:
        character_name = match.group(1)
        return f"{character_name}.png"
    
    return filename


def process_folder(folder_path="输出/头像"):
    """
    处理文件夹中的所有PNG文件
    
    Args:
        folder_path: 要处理的文件夹路径
    
    Returns:
        dict: 处理统计
    """
    stats = {
        "total": 0,
        "renamed": 0,
        "skipped": 0,
        "errors": []
    }
    
    if not os.path.exists(folder_path):
        print(f"错误：文件夹 '{folder_path}' 不存在！")
        return stats
    
    print(f"处理文件夹: {folder_path}")
    print("-" * 50)
    
    # 获取所有PNG文件
    png_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.png')]
    png_files.sort()
    
    stats["total"] = len(png_files)
    
    for filename in png_files:
        old_path = os.path.join(folder_path, filename)
        
        # 跳过分支文件
        if not os.path.isfile(old_path):
            continue
        
        new_filename = simplify_filename(filename)
        
        if new_filename == filename:
            # 文件名不需要修改
            print(f"跳过: {filename}")
            stats["skipped"] += 1
            continue
        
        new_path = os.path.join(folder_path, new_filename)
        
        # 检查目标文件是否已存在
        if os.path.exists(new_path):
            print(f"警告: 目标文件已存在，跳过: {filename} -> {new_filename}")
            stats["errors"].append(f"{filename}: 目标文件已存在")
            continue
        
        try:
            # 重命名文件
            os.rename(old_path, new_path)
            print(f"重命名: {filename} -> {new_filename}")
            stats["renamed"] += 1
        except Exception as e:
            print(f"错误: 重命名失败 {filename}: {e}")
            stats["errors"].append(f"{filename}: {e}")
    
    return stats


def main():
    """主函数"""
    print("=" * 50)
    print("简化头像文件名工具")
    print("=" * 50)
    print()
    
    # 处理输出/头像文件夹
    folder = "输出/头像"
    stats = process_folder(folder)
    
    # 打印统计
    print()
    print("-" * 50)
    print("处理完成！")
    print(f"总文件数: {stats['total']}")
    print(f"已重命名: {stats['renamed']}")
    print(f"已跳过: {stats['skipped']}")
    if stats['errors']:
        print(f"错误数: {len(stats['errors'])}")
        for error in stats['errors']:
            print(f"  - {error}")
    print("=" * 50)


if __name__ == "__main__":
    main()
