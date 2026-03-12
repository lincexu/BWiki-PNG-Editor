#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主处理流程模块
整合所有功能，处理图片
"""

import os
import shutil
from PIL import Image

from lookup_table import get_character_name, get_cloth_name
from filename_parser import parse_filename, get_learning_stage
from type_standards import detect_type_from_path, get_standard_size, get_standard_height, check_height_standard
from image_processor import center_crop_expand
from output_manager import ensure_output_dirs, generate_output_filename, get_full_output_path


def scan_image_folders(base_folder="图片"):
    """
    扫描图片文件夹，获取所有PNG文件
    
    Args:
        base_folder: 基础文件夹路径
    
    Returns:
        list: PNG文件路径列表
    """
    png_files = []
    
    if not os.path.exists(base_folder):
        print(f"警告：文件夹 '{base_folder}' 不存在")
        return png_files
    
    # 遍历文件夹获取所有PNG文件
    for root, dirs, files in os.walk(base_folder):
        for file in files:
            if file.lower().endswith('.png'):
                full_path = os.path.join(root, file)
                png_files.append(full_path)
    
    return sorted(png_files)


def process_single_image(img_path, base_input_folder="图片"):
    """
    处理单张图片的完整流程
    
    Args:
        img_path: 图片路径
        base_input_folder: 输入基础文件夹
    
    Returns:
        dict: 处理结果
    """
    result = {
        "success": False,
        "input_path": img_path,
        "output_path": None,
        "action": None,  # "processed", "copied", "skipped"
        "error": None
    }
    
    # 首先检测图片类型（用于失败时分类）
    type_name = detect_type_from_path(img_path)
    filename = os.path.basename(img_path)
    
    try:
        # 1. 解析文件名
        parse_result = parse_filename(filename)
        
        if not parse_result["success"]:
            # 文件名解析失败 -> 复制到非标准目录（按类型分类）
            result["error"] = f"文件名解析失败: {parse_result['error']}"
            # 如果无法检测类型，使用"头像"作为默认
            fallback_type = type_name if type_name else "头像"
            output_path = get_full_output_path(fallback_type, filename, is_standard=False)
            shutil.copy2(img_path, output_path)
            result["output_path"] = output_path
            result["action"] = "copied_failed"
            return result
        
        character_pinyin = parse_result["character_pinyin"]
        is_middle_school = parse_result["is_middle_school"]
        cloth_pinyin = parse_result["cloth_pinyin"]
        
        # 2. 查询对照表获取中文名
        character_name = get_character_name(character_pinyin)
        if not character_name:
            # 未找到角色名 -> 复制到非标准目录（按类型分类）
            result["error"] = f"未找到角色拼音对应的中文名: {character_pinyin}"
            fallback_type = type_name if type_name else "头像"
            output_path = get_full_output_path(fallback_type, filename, is_standard=False)
            shutil.copy2(img_path, output_path)
            result["output_path"] = output_path
            result["action"] = "copied_failed"
            return result
        
        cloth_name = get_cloth_name(cloth_pinyin)
        stage = get_learning_stage(is_middle_school)
        
        # 3. 检测图片类型
        if not type_name:
            # 无法检测类型 -> 复制到非标准目录
            result["error"] = "无法从路径检测图片类型"
            output_path = get_full_output_path("头像", filename, is_standard=False)
            shutil.copy2(img_path, output_path)
            result["output_path"] = output_path
            result["action"] = "copied_failed"
            return result
        
        # 4. 获取图片尺寸
        with Image.open(img_path) as img:
            img_width, img_height = img.size
        
        # 5. 获取标准尺寸
        std_size = get_standard_size(type_name)
        if not std_size:
            result["error"] = f"未找到类型 '{type_name}' 的标准尺寸"
            return result
        
        std_width, std_height = std_size
        
        # 6. 检查高度是否符合标准
        height_match = check_height_standard(img_height, type_name)
        width_match = (img_width == std_width)
        
        # 生成输出文件名
        output_filename = generate_output_filename(character_name, stage, cloth_name, type_name)
        
        if not height_match:
            # 高度不符合标准 -> 输出到非标准目录，保留原文件名
            output_path = get_full_output_path(type_name, filename, is_standard=False)
            result["action"] = "copied_nonstandard"
            result["reason"] = f"高度不符: {img_height}px != {std_height}px"
            
            # 复制文件
            shutil.copy2(img_path, output_path)
            result["output_path"] = output_path
            result["success"] = True
            
        elif width_match and height_match:
            # 尺寸完全符合标准 -> 直接复制到输出目录
            output_path = get_full_output_path(type_name, output_filename, is_standard=True)
            result["action"] = "copied_standard"
            
            shutil.copy2(img_path, output_path)
            result["output_path"] = output_path
            result["success"] = True
            
        else:
            # 高度符合但宽度不符 -> 进行裁剪/扩展
            output_path = get_full_output_path(type_name, output_filename, is_standard=True)
            result["action"] = "processed"
            result["reason"] = f"宽度调整: {img_width}px -> {std_width}px"
            
            # 处理图片
            with Image.open(img_path) as img:
                processed_img = center_crop_expand(img, std_width, std_height)
                processed_img.save(output_path, 'PNG')
            
            result["output_path"] = output_path
            result["success"] = True
        
        return result
        
    except Exception as e:
        result["error"] = f"处理异常: {str(e)}"
        return result


def process_batch(base_folder="图片"):
    """
    批量处理所有图片
    
    Args:
        base_folder: 基础文件夹路径
    
    Returns:
        dict: 处理统计
    """
    # 确保输出目录存在
    ensure_output_dirs()
    
    # 扫描所有图片
    print(f"扫描文件夹: {base_folder}")
    png_files = scan_image_folders(base_folder)
    print(f"找到 {len(png_files)} 个PNG文件")
    
    if not png_files:
        return {"total": 0, "success": 0, "failed": 0}
    
    # 统计
    stats = {
        "total": len(png_files),
        "success": 0,
        "failed": 0,
        "processed": 0,  # 裁剪/扩展
        "copied_standard": 0,  # 标准尺寸直接复制
        "copied_nonstandard": 0,  # 非标准复制
        "copied_failed": 0,  # 处理失败复制到非标准
        "by_type": {
            "头像": {"success": 0, "failed": 0},
            "半身": {"success": 0, "failed": 0},
            "立绘": {"success": 0, "failed": 0}
        }
    }
    
    # 处理每张图片
    print("\n开始处理图片...")
    for i, img_path in enumerate(png_files, 1):
        filename = os.path.basename(img_path)
        print(f"\n[{i}/{len(png_files)}] {filename}")
        
        result = process_single_image(img_path, base_folder)
        
        if result["success"]:
            stats["success"] += 1
            
            # 按动作统计
            if result["action"] == "processed":
                stats["processed"] += 1
            elif result["action"] == "copied_standard":
                stats["copied_standard"] += 1
            elif result["action"] == "copied_nonstandard":
                stats["copied_nonstandard"] += 1
            
            # 按类型统计
            type_name = detect_type_from_path(img_path)
            if type_name and type_name in stats["by_type"]:
                stats["by_type"][type_name]["success"] += 1
            
            # 输出处理信息
            if result["action"] == "processed":
                print(f"  ✓ 处理完成: {result['reason']}")
            elif result["action"] == "copied_nonstandard":
                print(f"  ⚠ 非标准: {result['reason']}")
            else:
                print(f"  ✓ 直接复制")
            print(f"  输出: {result['output_path']}")
            
        elif result["action"] == "copied_failed":
            # 处理失败但已复制到非标准目录
            stats["success"] += 1
            stats["copied_failed"] += 1
            print(f"  ⚠ 处理失败，已移至非标准: {result['error']}")
            print(f"  输出: {result['output_path']}")
            
        else:
            stats["failed"] += 1
            type_name = detect_type_from_path(img_path)
            if type_name and type_name in stats["by_type"]:
                stats["by_type"][type_name]["failed"] += 1
            print(f"  ✗ 失败: {result['error']}")
    
    return stats


def generate_report(stats):
    """
    生成处理报告
    
    Args:
        stats: 处理统计字典
    
    Returns:
        str: 报告文本
    """
    lines = []
    lines.append("\n" + "=" * 50)
    lines.append("处理报告")
    lines.append("=" * 50)
    lines.append(f"总图片数: {stats['total']}")
    lines.append(f"成功: {stats['success']}")
    lines.append(f"失败: {stats['failed']}")
    lines.append("")
    lines.append("处理详情:")
    lines.append(f"  - 裁剪/扩展: {stats['processed']}")
    lines.append(f"  - 标准尺寸直接复制: {stats['copied_standard']}")
    lines.append(f"  - 非标准复制: {stats['copied_nonstandard']}")
    lines.append(f"  - 处理失败移至非标准: {stats.get('copied_failed', 0)}")
    lines.append("")
    lines.append("按类型分布:")
    for type_name, type_stats in stats["by_type"].items():
        total_type = type_stats["success"] + type_stats["failed"]
        if total_type > 0:
            lines.append(f"  {type_name}: 成功 {type_stats['success']}, 失败 {type_stats['failed']}")
    lines.append("=" * 50)
    
    return "\n".join(lines)


if __name__ == "__main__":
    # 测试代码
    print("测试主处理流程模块...")
    
    # 测试扫描
    print("\n测试扫描功能:")
    files = scan_image_folders("原始")
    print(f"  找到 {len(files)} 个文件")
    if files:
        print(f"  第一个文件: {files[0]}")
    
    print("\n模块测试完成")
