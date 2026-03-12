#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片智能识别处理系统
主入口程序
"""

import sys
import os

# 确保当前目录在路径中
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main_processor import process_batch, generate_report


def print_help():
    """打印帮助信息"""
    print("""
图片智能识别处理系统

用法:
    python main.py [文件夹路径]

参数:
    文件夹路径    要处理的图片文件夹路径，默认为"原始"

示例:
    python main.py
    python main.py 原始
    python main.py C:/Users/xxx/Pictures/原始

说明:
    系统会根据图片文件名和位置进行智能识别和处理：
    1. 解析文件名格式: role_角色拼音[2][_服饰拼音][#编号].png
    2. 查询对照表获取角色和服饰的中文名
    3. 根据图片所在文件夹类型（头像/半身/全身）应用不同标准尺寸
    4. 按标准处理图片并输出到对应目录

输出:
    - 输出/头像/    头像类型处理结果
    - 输出/半身/    半身类型处理结果
    - 输出/立绘/    立绘类型处理结果
    - 非标准/       高度不符合标准的图片
""")


def main():
    """主函数"""
    # 解析命令行参数
    if len(sys.argv) > 1:
        if sys.argv[1] in ('-h', '--help', '/?'):
            print_help()
            return
        base_folder = sys.argv[1]
    else:
        base_folder = "图片"
    
    # 检查文件夹是否存在
    if not os.path.exists(base_folder):
        print(f"错误：文件夹 '{base_folder}' 不存在！")
        print(f"请确保文件夹存在，或使用绝对路径。")
        return 1
    
    if not os.path.isdir(base_folder):
        print(f"错误：'{base_folder}' 不是有效的文件夹！")
        return 1
    
    # 打印欢迎信息
    print("=" * 50)
    print("图片智能识别处理系统")
    print("=" * 50)
    print(f"输入文件夹: {os.path.abspath(base_folder)}")
    print("")
    
    # 执行批量处理
    try:
        stats = process_batch(base_folder)
        
        # 生成并打印报告
        report = generate_report(stats)
        print(report)
        
        # 返回状态码
        if stats['failed'] > 0:
            return 1
        return 0
        
    except KeyboardInterrupt:
        print("\n\n用户中断处理")
        return 130
    except Exception as e:
        print(f"\n处理过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
