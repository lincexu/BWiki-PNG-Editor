import os
from PIL import Image

def get_png_files(folder):
    """获取文件夹下所有PNG文件（不区分大小写）"""
    png_files = []
    for f in os.listdir(folder):
        if f.lower().endswith('.png'):
            png_files.append(os.path.join(folder, f))
    return png_files

def parse_ratio(ratio_str):
    """解析比例字符串，支持 '16:9' 或浮点数形式"""
    if ':' in ratio_str:
        parts = ratio_str.split(':')
        if len(parts) == 2:
            try:
                return float(parts[0]) / float(parts[1])
            except ValueError:
                pass
    try:
        return float(ratio_str)
    except ValueError:
        return None

def process_image(img_path, output_folder, target_w, target_h):
    """处理单张图片：居中粘贴到目标画布，超出部分裁剪"""
    try:
        with Image.open(img_path) as img:
            # 确保为RGBA模式，保留透明通道
            if img.mode != 'RGBA':
                img = img.convert('RGBA')
            
            # 创建透明背景的目标画布
            new_img = Image.new('RGBA', (target_w, target_h), (0, 0, 0, 0))
            
            # 计算居中粘贴位置
            x = (target_w - img.width) // 2
            y = (target_h - img.height) // 2
            
            # 粘贴原图，超出部分自动裁剪
            new_img.paste(img, (x, y), img)
            
            # 保存到输出文件夹
            base_name = os.path.basename(img_path)
            save_path = os.path.join(output_folder, base_name)
            new_img.save(save_path, 'PNG')
            print(f"已处理: {base_name}")
    except Exception as e:
        print(f"处理文件 {img_path} 时出错: {e}")

def main():
    print("=== PNG图片批量画布拓展/裁剪工具 ===")
    
    # 获取文件夹路径
    folder = input("请输入包含PNG图片的文件夹路径: ").strip()
    if not os.path.isdir(folder):
        print("错误：文件夹不存在！")
        return
    
    # 获取所有PNG文件
    png_files = get_png_files(folder)
    if not png_files:
        print("该文件夹下没有PNG图片。")
        return
    print(f"找到 {len(png_files)} 个PNG图片。")
    
    # 创建输出文件夹
    output_folder = os.path.join(folder, "output")
    os.makedirs(output_folder, exist_ok=True)
    
    # 选择模式
    print("\n请选择模式：")
    print("1 - 按比例模式（基于原图某一边和比例自动计算目标尺寸）")
    print("2 - 手动输入目标像素大小")
    mode = input("请输入数字1或2: ").strip()
    
    if mode == '1':
        # 比例模式（自动计算）
        print("\n比例类型：")
        print("1 - 使用原图比例")
        print("2 - 自定义比例")
        ratio_type = input("请选择1或2: ").strip()
        
        custom_ratio = None
        if ratio_type == '1':
            # 原图比例，每个图片单独计算，此处无需输入
            pass
        elif ratio_type == '2':
            ratio_str = input("请输入宽高比（例如 16:9 或 1.5）: ").strip()
            custom_ratio = parse_ratio(ratio_str)
            if custom_ratio is None:
                print("比例格式错误，请使用如 '16:9' 或 '1.5' 的格式。")
                return
        else:
            print("无效选择")
            return
        
        # 基于哪一边
        print("\n基于哪一边进行拓展/裁剪？")
        print("1 - 基于宽度（保持原图宽度不变，调整高度以符合比例）")
        print("2 - 基于高度（保持原图高度不变，调整宽度以符合比例）")
        base_side = input("请选择1或2: ").strip()
        if base_side not in ('1', '2'):
            print("无效选择")
            return
        
        # 逐个处理图片
        for img_path in png_files:
            with Image.open(img_path) as img:
                w, h = img.size
                # 确定使用的比例
                if ratio_type == '1':
                    # 原图比例
                    current_ratio = w / h if h != 0 else 1.0
                else:
                    current_ratio = custom_ratio
                
                # 根据选择基于哪一边计算目标尺寸
                if base_side == '1':  # 基于宽度，保持原图宽度不变
                    target_w = w
                    target_h = round(w / current_ratio)  # 高度 = 宽度 / 比例
                else:  # 基于高度，保持原图高度不变
                    target_h = h
                    target_w = round(h * current_ratio)   # 宽度 = 高度 * 比例
            
            # 处理图片
            process_image(img_path, output_folder, target_w, target_h)
    
    elif mode == '2':
        # 手动输入像素模式
        try:
            target_w = int(input("请输入目标宽度（像素）: ").strip())
            target_h = int(input("请输入目标高度（像素）: ").strip())
        except ValueError:
            print("宽度和高度必须为整数")
            return
        
        for img_path in png_files:
            process_image(img_path, output_folder, target_w, target_h)
    
    else:
        print("无效模式选择")
        return
    
    print(f"\n所有图片处理完成！结果保存在: {output_folder}")

if __name__ == "__main__":
    main()