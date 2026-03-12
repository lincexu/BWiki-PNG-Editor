#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片处理核心模块
处理图片的裁剪和扩展
"""

from PIL import Image


def center_crop_expand(img, target_width, target_height):
    """
    以图片中心为基点，调整图片到目标尺寸
    - 如果原图大于目标尺寸：裁剪两侧/上下
    - 如果原图小于目标尺寸：扩展画布（透明背景）
    
    Args:
        img: PIL Image对象
        target_width: 目标宽度
        target_height: 目标高度
    
    Returns:
        PIL Image: 处理后的图片
    """
    # 确保图片为RGBA模式
    if img.mode != 'RGBA':
        img = img.convert('RGBA')
    
    orig_width, orig_height = img.size
    
    # 如果尺寸已经符合标准，直接返回
    if orig_width == target_width and orig_height == target_height:
        return img
    
    # 创建透明背景的目标画布
    new_img = Image.new('RGBA', (target_width, target_height), (0, 0, 0, 0))
    
    # 计算居中位置
    x_offset = (target_width - orig_width) // 2
    y_offset = (target_height - orig_height) // 2
    
    # 粘贴原图
    new_img.paste(img, (x_offset, y_offset), img)
    
    return new_img


def process_image_file(input_path, output_path, target_width, target_height):
    """
    处理单张图片文件
    
    Args:
        input_path: 输入图片路径
        output_path: 输出图片路径
        target_width: 目标宽度
        target_height: 目标高度
    
    Returns:
        bool: 是否成功
    """
    try:
        with Image.open(input_path) as img:
            # 处理图片
            processed_img = center_crop_expand(img, target_width, target_height)
            
            # 保存图片
            processed_img.save(output_path, 'PNG')
            return True
    except Exception as e:
        print(f"处理图片失败 {input_path}: {e}")
        return False


if __name__ == "__main__":
    # 测试代码
    print("测试图片处理模块...")
    
    # 创建一个测试图片
    from PIL import ImageDraw
    
    # 创建400x450的测试图片（模拟需要扩展宽度的情况）
    test_img = Image.new('RGBA', (400, 450), (255, 0, 0, 255))
    draw = ImageDraw.Draw(test_img)
    draw.rectangle([100, 100, 300, 350], fill=(0, 255, 0, 255))
    test_img.save("test_input.png")
    
    print("\n测试1: 扩展宽度 (400x450 -> 450x450)")
    with Image.open("test_input.png") as img:
        result = center_crop_expand(img, 450, 450)
        result.save("test_output_expand.png")
        print(f"  输出尺寸: {result.size}")
    
    # 创建500x450的测试图片（模拟需要裁剪宽度的情况）
    test_img2 = Image.new('RGBA', (500, 450), (0, 0, 255, 255))
    draw2 = ImageDraw.Draw(test_img2)
    draw2.rectangle([100, 100, 400, 350], fill=(255, 255, 0, 255))
    test_img2.save("test_input2.png")
    
    print("\n测试2: 裁剪宽度 (500x450 -> 450x450)")
    with Image.open("test_input2.png") as img:
        result = center_crop_expand(img, 450, 450)
        result.save("test_output_crop.png")
        print(f"  输出尺寸: {result.size}")
    
    # 清理测试文件
    import os
    os.remove("test_input.png")
    os.remove("test_input2.png")
    os.remove("test_output_expand.png")
    os.remove("test_output_crop.png")
    
    print("\n测试完成")
