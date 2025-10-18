"""
图片批量处理脚本
功能：
1. 统一图片尺寸（保持宽高比）
2. 压缩图片大小
3. 支持批量处理
"""

from PIL import Image
import os
from pathlib import Path

# ========== 配置参数 ==========
# 目标尺寸（会保持宽高比，取最大边）
MAX_WIDTH = 1920      # 最大宽度
MAX_HEIGHT = 1080     # 最大高度

# 压缩质量（1-100，95 是高质量，85 是平衡，75 是小文件）
QUALITY = 85

# 输入输出目录
INPUT_DIR = "."       # 当前目录
OUTPUT_DIR = "processed"  # 输出到 processed 文件夹

# 支持的图片格式
SUPPORTED_FORMATS = ('.jpg', '.jpeg', '.png', '.webp', '.bmp')

# ========== 核心处理函数 ==========

def resize_image(image, max_width=MAX_WIDTH, max_height=MAX_HEIGHT):
    """
    调整图片大小，保持宽高比
    
    参数:
        image: PIL Image 对象
        max_width: 最大宽度
        max_height: 最大高度
    
    返回:
        调整后的 PIL Image 对象
    """
    # 获取原始尺寸
    orig_width, orig_height = image.size
    
    # 计算缩放比例
    width_ratio = max_width / orig_width
    height_ratio = max_height / orig_height
    
    # 选择较小的比例，确保不超出最大尺寸
    ratio = min(width_ratio, height_ratio, 1.0)  # 1.0 表示不放大
    
    # 如果图片已经小于目标尺寸，不需要调整
    if ratio >= 1.0:
        print(f"  → 图片尺寸已经合适 ({orig_width}×{orig_height})，跳过调整")
        return image
    
    # 计算新尺寸
    new_width = int(orig_width * ratio)
    new_height = int(orig_height * ratio)
    
    print(f"  → 调整尺寸: {orig_width}×{orig_height} → {new_width}×{new_height}")
    
    # 使用高质量的 LANCZOS 算法调整大小
    return image.resize((new_width, new_height), Image.Resampling.LANCZOS)


def compress_image(input_path, output_path, max_width=MAX_WIDTH, max_height=MAX_HEIGHT, quality=QUALITY):
    """
    压缩单张图片
    
    参数:
        input_path: 输入图片路径
        output_path: 输出图片路径
        max_width: 最大宽度
        max_height: 最大高度
        quality: 压缩质量 (1-100)
    """
    try:
        # 打开图片
        with Image.open(input_path) as img:
            # 转换 RGBA 为 RGB（PNG 透明背景处理）
            if img.mode in ('RGBA', 'LA', 'P'):
                # 创建白色背景
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            
            # 获取原始文件大小
            orig_size = os.path.getsize(input_path) / 1024  # KB
            
            # 调整大小
            img = resize_image(img, max_width, max_height)
            
            # 保存压缩后的图片
            img.save(
                output_path,
                'JPEG',
                quality=quality,
                optimize=True,  # 优化文件大小
                progressive=True  # 渐进式加载
            )
            
            # 获取压缩后文件大小
            new_size = os.path.getsize(output_path) / 1024  # KB
            
            # 计算压缩率
            compression_ratio = ((orig_size - new_size) / orig_size * 100) if orig_size > 0 else 0
            
            print(f"  → 压缩完成: {orig_size:.1f}KB → {new_size:.1f}KB (减少 {compression_ratio:.1f}%)")
            
    except Exception as e:
        print(f"  ✗ 处理失败: {str(e)}")


def batch_process(input_dir=INPUT_DIR, output_dir=OUTPUT_DIR):
    """
    批量处理目录中的所有图片
    
    参数:
        input_dir: 输入目录
        output_dir: 输出目录
    """
    # 创建输出目录
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    # 获取所有图片文件
    input_path = Path(input_dir)
    image_files = [
        f for f in input_path.iterdir() 
        if f.is_file() and f.suffix.lower() in SUPPORTED_FORMATS
    ]
    
    if not image_files:
        print(f"❌ 在 '{input_dir}' 目录中没有找到支持的图片文件")
        print(f"支持的格式: {', '.join(SUPPORTED_FORMATS)}")
        return
    
    print(f"📸 找到 {len(image_files)} 张图片")
    print(f"⚙️  处理配置: 最大尺寸 {MAX_WIDTH}×{MAX_HEIGHT}, 质量 {QUALITY}")
    print(f"📁 输出目录: {output_dir}")
    print("-" * 60)
    
    # 处理每张图片
    success_count = 0
    for i, img_file in enumerate(image_files, 1):
        print(f"\n[{i}/{len(image_files)}] 处理: {img_file.name}")
        
        # 生成输出文件名（统一为 .jpg）
        output_file = output_path / f"{img_file.stem}.jpg"
        
        # 处理图片
        compress_image(img_file, output_file)
        success_count += 1
    
    print("\n" + "=" * 60)
    print(f"✅ 处理完成! 成功: {success_count}/{len(image_files)}")
    print(f"📁 处理后的图片保存在: {output_dir}")


def process_single_image(input_path, output_path=None):
    """
    处理单张图片
    
    参数:
        input_path: 输入图片路径
        output_path: 输出图片路径（可选，默认为 processed/原文件名.jpg）
    """
    input_file = Path(input_path)
    
    if not input_file.exists():
        print(f"❌ 文件不存在: {input_path}")
        return
    
    if not input_file.suffix.lower() in SUPPORTED_FORMATS:
        print(f"❌ 不支持的格式: {input_file.suffix}")
        print(f"支持的格式: {', '.join(SUPPORTED_FORMATS)}")
        return
    
    # 如果没有指定输出路径，使用默认
    if output_path is None:
        output_dir = Path(OUTPUT_DIR)
        output_dir.mkdir(exist_ok=True)
        output_path = output_dir / f"{input_file.stem}.jpg"
    
    print(f"📸 处理单张图片: {input_file.name}")
    print(f"⚙️  处理配置: 最大尺寸 {MAX_WIDTH}×{MAX_HEIGHT}, 质量 {QUALITY}")
    print("-" * 60)
    
    compress_image(input_file, output_path)
    
    print("\n" + "=" * 60)
    print(f"✅ 处理完成!")
    print(f"📁 输出文件: {output_path}")


# ========== 主程序 ==========

if __name__ == "__main__":
    import sys
    
    print("=" * 60)
    print("🖼️  图片批量处理工具")
    print("=" * 60)
    
    # 检查命令行参数
    if len(sys.argv) > 1:
        # 处理单张图片
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
        process_single_image(input_file, output_file)
    else:
        # 批量处理当前目录
        batch_process()
    
    print("\n" + "=" * 60)
    print("🎉 完成！")
    print("=" * 60)