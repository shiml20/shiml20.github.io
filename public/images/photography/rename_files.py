"""
文件批量重命名脚本
功能：
1. 按序号重命名（photo_1.jpg, photo_2.jpg...）
2. 添加前缀/后缀
3. 替换文件名中的文字
4. 支持多种命名模式
"""

import os
from pathlib import Path
import re

# ========== 配置参数 ==========

# 工作目录
WORK_DIR = "processed"  # 当前目录

# 支持的图片格式
SUPPORTED_FORMATS = ('.jpg', '.jpeg', '.png', '.webp', '.bmp', '.gif')

# ========== 重命名模式 ==========

def rename_with_numbers(directory=WORK_DIR, prefix="photo", start_number=1, padding=2):
    """
    按序号重命名文件
    
    参数:
        directory: 工作目录
        prefix: 前缀名称
        start_number: 起始序号
        padding: 序号位数（2 表示 01, 02, 3 表示 001, 002）
    
    示例:
        photo_01.jpg, photo_02.jpg, photo_03.jpg...
    """
    path = Path(directory)
    files = sorted([f for f in path.iterdir() if f.is_file() and f.suffix.lower() in SUPPORTED_FORMATS])
    
    if not files:
        print("❌ 没有找到支持的图片文件")
        return
    
    print(f"📸 找到 {len(files)} 个文件")
    print(f"🔄 重命名模式: {prefix}_{{序号}}{files[0].suffix}")
    print("-" * 60)
    
    # 预览重命名
    print("📋 重命名预览:")
    renames = []
    for i, file in enumerate(files, start=start_number):
        new_name = f"{prefix}_{str(i).zfill(padding)}{file.suffix.lower()}"
        renames.append((file, new_name))
        print(f"  {file.name} → {new_name}")
    
    # 确认
    confirm = input("\n确认重命名? (y/n): ").lower().strip()
    if confirm != 'y':
        print("❌ 已取消")
        return
    
    # 执行重命名
    print("\n" + "-" * 60)
    success_count = 0
    for old_file, new_name in renames:
        try:
            new_path = path / new_name
            # 如果目标文件已存在，添加时间戳避免覆盖
            if new_path.exists():
                import time
                timestamp = int(time.time())
                new_name = f"{prefix}_{str(i).zfill(padding)}_{timestamp}{old_file.suffix.lower()}"
                new_path = path / new_name
            
            old_file.rename(new_path)
            print(f"  ✓ {old_file.name} → {new_name}")
            success_count += 1
        except Exception as e:
            print(f"  ✗ {old_file.name} 失败: {str(e)}")
    
    print("\n" + "=" * 60)
    print(f"✅ 完成! 成功重命名 {success_count}/{len(files)} 个文件")


def add_prefix(directory=WORK_DIR, prefix="IMG"):
    """
    给所有文件添加前缀
    
    参数:
        directory: 工作目录
        prefix: 要添加的前缀
    
    示例:
        photo.jpg → IMG_photo.jpg
    """
    path = Path(directory)
    files = sorted([f for f in path.iterdir() if f.is_file() and f.suffix.lower() in SUPPORTED_FORMATS])
    
    if not files:
        print("❌ 没有找到支持的图片文件")
        return
    
    print(f"📸 找到 {len(files)} 个文件")
    print(f"🔄 添加前缀: {prefix}_")
    print("-" * 60)
    
    # 预览
    print("📋 重命名预览:")
    renames = []
    for file in files:
        new_name = f"{prefix}_{file.name}"
        renames.append((file, new_name))
        print(f"  {file.name} → {new_name}")
    
    # 确认
    confirm = input("\n确认重命名? (y/n): ").lower().strip()
    if confirm != 'y':
        print("❌ 已取消")
        return
    
    # 执行
    print("\n" + "-" * 60)
    success_count = 0
    for old_file, new_name in renames:
        try:
            new_path = path / new_name
            if new_path.exists():
                print(f"  ⚠ {new_name} 已存在，跳过")
                continue
            old_file.rename(new_path)
            print(f"  ✓ {old_file.name} → {new_name}")
            success_count += 1
        except Exception as e:
            print(f"  ✗ {old_file.name} 失败: {str(e)}")
    
    print("\n" + "=" * 60)
    print(f"✅ 完成! 成功重命名 {success_count}/{len(files)} 个文件")


def add_suffix(directory=WORK_DIR, suffix="_compressed"):
    """
    给所有文件添加后缀（在扩展名前）
    
    参数:
        directory: 工作目录
        suffix: 要添加的后缀
    
    示例:
        photo.jpg → photo_compressed.jpg
    """
    path = Path(directory)
    files = sorted([f for f in path.iterdir() if f.is_file() and f.suffix.lower() in SUPPORTED_FORMATS])
    
    if not files:
        print("❌ 没有找到支持的图片文件")
        return
    
    print(f"📸 找到 {len(files)} 个文件")
    print(f"🔄 添加后缀: {suffix}")
    print("-" * 60)
    
    # 预览
    print("📋 重命名预览:")
    renames = []
    for file in files:
        new_name = f"{file.stem}{suffix}{file.suffix}"
        renames.append((file, new_name))
        print(f"  {file.name} → {new_name}")
    
    # 确认
    confirm = input("\n确认重命名? (y/n): ").lower().strip()
    if confirm != 'y':
        print("❌ 已取消")
        return
    
    # 执行
    print("\n" + "-" * 60)
    success_count = 0
    for old_file, new_name in renames:
        try:
            new_path = path / new_name
            if new_path.exists():
                print(f"  ⚠ {new_name} 已存在，跳过")
                continue
            old_file.rename(new_path)
            print(f"  ✓ {old_file.name} → {new_name}")
            success_count += 1
        except Exception as e:
            print(f"  ✗ {old_file.name} 失败: {str(e)}")
    
    print("\n" + "=" * 60)
    print(f"✅ 完成! 成功重命名 {success_count}/{len(files)} 个文件")


def replace_text(directory=WORK_DIR, old_text="", new_text=""):
    """
    替换文件名中的文字
    
    参数:
        directory: 工作目录
        old_text: 要替换的文字
        new_text: 新文字
    
    示例:
        IMG_1234.jpg → Photo_1234.jpg (old_text="IMG", new_text="Photo")
    """
    if not old_text:
        print("❌ 请指定要替换的文字")
        return
    
    path = Path(directory)
    files = sorted([f for f in path.iterdir() if f.is_file() and f.suffix.lower() in SUPPORTED_FORMATS])
    
    # 只处理包含目标文字的文件
    files = [f for f in files if old_text in f.stem]
    
    if not files:
        print(f"❌ 没有找到包含 '{old_text}' 的文件")
        return
    
    print(f"📸 找到 {len(files)} 个包含 '{old_text}' 的文件")
    print(f"🔄 替换: '{old_text}' → '{new_text}'")
    print("-" * 60)
    
    # 预览
    print("📋 重命名预览:")
    renames = []
    for file in files:
        new_stem = file.stem.replace(old_text, new_text)
        new_name = f"{new_stem}{file.suffix}"
        renames.append((file, new_name))
        print(f"  {file.name} → {new_name}")
    
    # 确认
    confirm = input("\n确认重命名? (y/n): ").lower().strip()
    if confirm != 'y':
        print("❌ 已取消")
        return
    
    # 执行
    print("\n" + "-" * 60)
    success_count = 0
    for old_file, new_name in renames:
        try:
            new_path = path / new_name
            if new_path.exists():
                print(f"  ⚠ {new_name} 已存在，跳过")
                continue
            old_file.rename(new_path)
            print(f"  ✓ {old_file.name} → {new_name}")
            success_count += 1
        except Exception as e:
            print(f"  ✗ {old_file.name} 失败: {str(e)}")
    
    print("\n" + "=" * 60)
    print(f"✅ 完成! 成功重命名 {success_count}/{len(files)} 个文件")


def remove_spaces(directory=WORK_DIR, replace_with="_"):
    """
    移除文件名中的空格
    
    参数:
        directory: 工作目录
        replace_with: 用什么替换空格（默认下划线）
    
    示例:
        My Photo 1.jpg → My_Photo_1.jpg
    """
    path = Path(directory)
    files = sorted([f for f in path.iterdir() if f.is_file() and f.suffix.lower() in SUPPORTED_FORMATS])
    
    # 只处理包含空格的文件
    files = [f for f in files if ' ' in f.stem]
    
    if not files:
        print("❌ 没有找到包含空格的文件")
        return
    
    print(f"📸 找到 {len(files)} 个包含空格的文件")
    print(f"🔄 替换空格为: '{replace_with}'")
    print("-" * 60)
    
    # 预览
    print("📋 重命名预览:")
    renames = []
    for file in files:
        new_stem = file.stem.replace(' ', replace_with)
        new_name = f"{new_stem}{file.suffix}"
        renames.append((file, new_name))
        print(f"  {file.name} → {new_name}")
    
    # 确认
    confirm = input("\n确认重命名? (y/n): ").lower().strip()
    if confirm != 'y':
        print("❌ 已取消")
        return
    
    # 执行
    print("\n" + "-" * 60)
    success_count = 0
    for old_file, new_name in renames:
        try:
            new_path = path / new_name
            if new_path.exists():
                print(f"  ⚠ {new_name} 已存在，跳过")
                continue
            old_file.rename(new_path)
            print(f"  ✓ {old_file.name} → {new_name}")
            success_count += 1
        except Exception as e:
            print(f"  ✗ {old_file.name} 失败: {str(e)}")
    
    print("\n" + "=" * 60)
    print(f"✅ 完成! 成功重命名 {success_count}/{len(files)} 个文件")


def lowercase_extensions(directory=WORK_DIR):
    """
    将所有文件扩展名转为小写
    
    示例:
        photo.JPG → photo.jpg
        image.PNG → image.png
    """
    path = Path(directory)
    files = sorted([f for f in path.iterdir() if f.is_file() and f.suffix.lower() in SUPPORTED_FORMATS])
    
    # 只处理扩展名不是小写的文件
    files = [f for f in files if f.suffix != f.suffix.lower()]
    
    if not files:
        print("✅ 所有文件扩展名已经是小写")
        return
    
    print(f"📸 找到 {len(files)} 个扩展名需要转换的文件")
    print(f"🔄 转换为小写扩展名")
    print("-" * 60)
    
    # 预览
    print("📋 重命名预览:")
    renames = []
    for file in files:
        new_name = f"{file.stem}{file.suffix.lower()}"
        renames.append((file, new_name))
        print(f"  {file.name} → {new_name}")
    
    # 确认
    confirm = input("\n确认重命名? (y/n): ").lower().strip()
    if confirm != 'y':
        print("❌ 已取消")
        return
    
    # 执行
    print("\n" + "-" * 60)
    success_count = 0
    for old_file, new_name in renames:
        try:
            new_path = path / new_name
            old_file.rename(new_path)
            print(f"  ✓ {old_file.name} → {new_name}")
            success_count += 1
        except Exception as e:
            print(f"  ✗ {old_file.name} 失败: {str(e)}")
    
    print("\n" + "=" * 60)
    print(f"✅ 完成! 成功重命名 {success_count}/{len(files)} 个文件")


def rename_by_category(directory=WORK_DIR, categories=None):
    """
    按分类重命名（适合摄影作品分类）
    
    参数:
        directory: 工作目录
        categories: 分类字典 {分类名: 文件数量}
    
    示例:
        categories = {
            'sunset': 3,    # sunset_01.jpg, sunset_02.jpg, sunset_03.jpg
            'city': 2,      # city_01.jpg, city_02.jpg
            'nature': 4     # nature_01.jpg, nature_02.jpg...
        }
    """
    if not categories:
        print("❌ 请提供分类信息")
        print("\n示例:")
        print("categories = {")
        print("    'sunset': 3,  # 前3张命名为 sunset_01, sunset_02, sunset_03")
        print("    'city': 2,    # 接下来2张命名为 city_01, city_02")
        print("    'nature': 4   # 再接下来4张命名为 nature_01, nature_02...")
        print("}")
        return
    
    path = Path(directory)
    files = sorted([f for f in path.iterdir() if f.is_file() and f.suffix.lower() in SUPPORTED_FORMATS])
    
    total_needed = sum(categories.values())
    if len(files) < total_needed:
        print(f"❌ 文件数量不足: 需要 {total_needed} 个，但只找到 {len(files)} 个")
        return
    
    print(f"📸 找到 {len(files)} 个文件")
    print(f"🔄 按分类重命名")
    print("-" * 60)
    
    # 生成重命名映射
    print("📋 重命名预览:")
    renames = []
    file_index = 0
    
    for category, count in categories.items():
        for i in range(1, count + 1):
            if file_index >= len(files):
                break
            old_file = files[file_index]
            new_name = f"{category}_{str(i).zfill(2)}{old_file.suffix.lower()}"
            renames.append((old_file, new_name))
            print(f"  {old_file.name} → {new_name}")
            file_index += 1
    
    # 如果还有剩余文件
    if file_index < len(files):
        print(f"\n⚠️  还有 {len(files) - file_index} 个文件未分配分类")
    
    # 确认
    confirm = input("\n确认重命名? (y/n): ").lower().strip()
    if confirm != 'y':
        print("❌ 已取消")
        return
    
    # 执行
    print("\n" + "-" * 60)
    success_count = 0
    for old_file, new_name in renames:
        try:
            new_path = path / new_name
            if new_path.exists():
                print(f"  ⚠ {new_name} 已存在，跳过")
                continue
            old_file.rename(new_path)
            print(f"  ✓ {old_file.name} → {new_name}")
            success_count += 1
        except Exception as e:
            print(f"  ✗ {old_file.name} 失败: {str(e)}")
    
    print("\n" + "=" * 60)
    print(f"✅ 完成! 成功重命名 {success_count}/{len(renames)} 个文件")


# ========== 交互式菜单 ==========

def interactive_menu():
    """
    交互式菜单
    """
    print("\n" + "=" * 60)
    print("🔄 文件批量重命名工具")
    print("=" * 60)
    print("\n请选择操作:")
    print("1. 按序号重命名 (photo_01.jpg, photo_02.jpg...)")
    print("2. 添加前缀 (prefix_原文件名)")
    print("3. 添加后缀 (原文件名_suffix)")
    print("4. 替换文字 (将文件名中的某些文字替换)")
    print("5. 移除空格 (用下划线替换空格)")
    print("6. 扩展名转小写 (.JPG → .jpg)")
    print("7. 按分类重命名 (适合摄影作品分类)")
    print("0. 退出")
    print("-" * 60)
    
    choice = input("请输入选项 (0-7): ").strip()
    
    if choice == '1':
        prefix = input("请输入前缀名称 (默认: photo): ").strip() or "photo"
        start = input("起始序号 (默认: 1): ").strip()
        start = int(start) if start.isdigit() else 1
        padding = input("序号位数 (默认: 2): ").strip()
        padding = int(padding) if padding.isdigit() else 2
        rename_with_numbers(prefix=prefix, start_number=start, padding=padding)
    
    elif choice == '2':
        prefix = input("请输入要添加的前缀: ").strip()
        if prefix:
            add_prefix(prefix=prefix)
        else:
            print("❌ 前缀不能为空")
    
    elif choice == '3':
        suffix = input("请输入要添加的后缀 (默认: _compressed): ").strip() or "_compressed"
        add_suffix(suffix=suffix)
    
    elif choice == '4':
        old_text = input("要替换的文字: ").strip()
        new_text = input("新文字: ").strip()
        if old_text:
            replace_text(old_text=old_text, new_text=new_text)
        else:
            print("❌ 要替换的文字不能为空")
    
    elif choice == '5':
        replace_with = input("用什么替换空格 (默认: _): ").strip() or "_"
        remove_spaces(replace_with=replace_with)
    
    elif choice == '6':
        lowercase_extensions()
    
    elif choice == '7':
        print("\n示例: sunset:3,city:2,nature:4")
        print("表示前3张命名为 sunset_01/02/03, 接下来2张为 city_01/02, 再4张为 nature_01-04")
        category_input = input("\n请输入分类 (格式: 分类1:数量1,分类2:数量2...): ").strip()
        if category_input:
            try:
                categories = {}
                for item in category_input.split(','):
                    name, count = item.split(':')
                    categories[name.strip()] = int(count.strip())
                rename_by_category(categories=categories)
            except:
                print("❌ 格式错误，请按照示例输入")
        else:
            print("❌ 输入不能为空")
    
    elif choice == '0':
        print("👋 再见!")
        return
    
    else:
        print("❌ 无效选项")


# ========== 主程序 ==========

if __name__ == "__main__":
    import sys
    
    # 如果有命令行参数，使用快速模式
    if len(sys.argv) > 1:
        mode = sys.argv[1]
        
        if mode == 'number':
            # python rename_files.py number photo 1 2
            prefix = sys.argv[2] if len(sys.argv) > 2 else "photo"
            start = int(sys.argv[3]) if len(sys.argv) > 3 else 1
            padding = int(sys.argv[4]) if len(sys.argv) > 4 else 2
            rename_with_numbers(prefix=prefix, start_number=start, padding=padding)
        
        elif mode == 'prefix':
            # python rename_files.py prefix IMG
            prefix = sys.argv[2] if len(sys.argv) > 2 else "IMG"
            add_prefix(prefix=prefix)
        
        elif mode == 'suffix':
            # python rename_files.py suffix _compressed
            suffix = sys.argv[2] if len(sys.argv) > 2 else "_compressed"
            add_suffix(suffix=suffix)
        
        elif mode == 'replace':
            # python rename_files.py replace old new
            if len(sys.argv) >= 4:
                replace_text(old_text=sys.argv[2], new_text=sys.argv[3])
            else:
                print("❌ 用法: python rename_files.py replace <old_text> <new_text>")
        
        elif mode == 'spaces':
            # python rename_files.py spaces _
            replace_with = sys.argv[2] if len(sys.argv) > 2 else "_"
            remove_spaces(replace_with=replace_with)
        
        elif mode == 'lowercase':
            # python rename_files.py lowercase
            lowercase_extensions()
        
        else:
            print(f"❌ 未知模式: {mode}")
            print("可用模式: number, prefix, suffix, replace, spaces, lowercase")
    
    else:
        # 交互式菜单
        interactive_menu()