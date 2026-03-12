#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
import sys

def rename_files_by_dirname(target_dir):
    """
    将目标目录下所有匹配 '前缀+数字+扩展名' 的文件重命名为 '前缀+目录名+扩展名'。
    前缀限定为 xxx 和 yyy（不区分大小写）。
    """
    # 获取目标目录的绝对路径，并确保其存在
    target_dir = os.path.abspath(target_dir)
    if not os.path.isdir(target_dir):
        print(f"错误：目录 '{target_dir}' 不存在或不是文件夹。")
        return

    # 获取目录名（最后一级）
    dir_name = os.path.basename(target_dir)
    if not dir_name:
        print("警告：目录名为空，将使用当前目录名。")
        dir_name = os.path.basename(os.getcwd())

    print(f"\n正在处理目录：{target_dir}")
    print(f"目录名：{dir_name}")

    # 编译正则：匹配 xxx 或 yyy 开头，后跟至少一位数字，最后可能有扩展名
    pattern = re.compile(r'^(xxx|yyy)(\d+)(\.[^.]*)?$', re.IGNORECASE)

    renamed_count = 0
    for filename in os.listdir(target_dir):
        filepath = os.path.join(target_dir, filename)
        if not os.path.isfile(filepath):
            continue  # 跳过子目录

        match = pattern.match(filename)
        if match:
            prefix = match.group(1)   # xxx 或 yyy（保持原大小写）
            ext = match.group(3) or ''  # 扩展名，可能为空
            new_basename = prefix + dir_name + ext
            new_path = os.path.join(target_dir, new_basename)

            # 若新文件名已存在，添加数字后缀避免覆盖
            counter = 1
            original_new_path = new_path
            while os.path.exists(new_path):
                base, ext = os.path.splitext(original_new_path)
                new_path = f"{base}_{counter}{ext}"
                counter += 1

            try:
                os.rename(filepath, new_path)
                print(f"已重命名：{filename} -> {os.path.basename(new_path)}")
                renamed_count += 1
            except OSError as e:
                print(f"重命名失败：{filename} -> {e}")

    print(f"目录 {target_dir} 处理完成，共重命名 {renamed_count} 个文件。\n")

def interactive_mode():
    """交互式连续处理文件夹"""
    print("===== 批量重命名工具（交互模式）=====")
    print("规则：将文件夹内以 xxx 或 yyy 开头后跟数字的文件，重命名为 '前缀+文件夹名+扩展名'。")
    print("输入文件夹路径开始处理，直接回车退出程序。\n")

    while True:
        dir_input = input("请输入文件夹路径（回车退出）: ").strip()
        if not dir_input:
            print("退出程序。")
            break
        rename_files_by_dirname(dir_input)

def main():
    # 如果命令行提供了参数，则批量处理这些目录后退出
    if len(sys.argv) > 1:
        dirs_to_process = sys.argv[1:]
        print("命令行模式：处理以下目录")
        for dir_path in dirs_to_process:
            rename_files_by_dirname(dir_path)
        print("所有指定目录处理完毕。")
    else:
        # 无参数时进入交互模式
        interactive_mode()

if __name__ == "__main__":
    main()