# 图片处理脚本使用指南

## 📋 功能特性

✅ **统一尺寸** - 自动调整到指定最大尺寸，保持宽高比
✅ **智能压缩** - 减小文件大小，保持画质
✅ **批量处理** - 一次处理多张图片
✅ **格式转换** - 统一输出为 JPG 格式
✅ **透明背景处理** - PNG 透明背景自动转为白色

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install Pillow
```

### 2. 准备图片

将需要处理的图片放到 `photography` 目录下：

```
photography/
├── change_pic.py      ← 处理脚本
├── photo1.jpg
├── photo2.png
├── photo3.jpeg
└── ...
```

### 3. 运行脚本

#### 方式一：批量处理当前目录所有图片

```bash
cd /Users/shiml20/Documents/code/cv/public/images/photography
python change_pic.py
```

**结果**：
- 所有图片被处理后保存到 `processed` 文件夹
- 原图片保持不变

#### 方式二：处理单张图片

```bash
python change_pic.py photo1.jpg
```

#### 方式三：指定输出路径

```bash
python change_pic.py photo1.jpg output/compressed.jpg
```

## ⚙️ 配置参数

在脚本顶部可以修改这些参数：

```python
# 最大尺寸设置
MAX_WIDTH = 1920      # 最大宽度（像素）
MAX_HEIGHT = 1080     # 最大高度（像素）

# 压缩质量设置（1-100）
QUALITY = 85          # 推荐值：
                      # 95 = 高质量，大文件
                      # 85 = 平衡（推荐）
                      # 75 = 小文件，质量略降
                      # 60 = 很小，质量明显下降

# 目录设置
INPUT_DIR = "."       # 输入目录（. 表示当前目录）
OUTPUT_DIR = "processed"  # 输出目录
```

## 📊 处理示例

### 输入
```
photo.jpg
- 尺寸: 4000×3000 像素
- 大小: 2.5 MB
```

### 输出（MAX_WIDTH=1920, MAX_HEIGHT=1080, QUALITY=85）
```
photo.jpg
- 尺寸: 1440×1080 像素（保持 4:3 比例）
- 大小: 380 KB
- 压缩率: 84.8%
```

## 🎯 使用场景

### 场景 1：网站图片优化（推荐设置）
```python
MAX_WIDTH = 1920
MAX_HEIGHT = 1080
QUALITY = 85
```
**适合**：摄影作品展示、个人网站

### 场景 2：缩略图生成
```python
MAX_WIDTH = 800
MAX_HEIGHT = 600
QUALITY = 80
```
**适合**：图片列表、相册缩略图

### 场景 3：高质量保留
```python
MAX_WIDTH = 2560
MAX_HEIGHT = 1440
QUALITY = 95
```
**适合**：需要高清展示的重要图片

### 场景 4：极度压缩
```python
MAX_WIDTH = 1200
MAX_HEIGHT = 800
QUALITY = 75
```
**适合**：移动端优化、快速加载

## 📝 运行示例输出

```
============================================================
🖼️  图片批量处理工具
============================================================
📸 找到 4 张图片
⚙️  处理配置: 最大尺寸 1920×1080, 质量 85
📁 输出目录: processed
------------------------------------------------------------

[1/4] 处理: sunset.jpg
  → 调整尺寸: 4000×3000 → 1440×1080
  → 压缩完成: 2543.2KB → 387.5KB (减少 84.8%)

[2/4] 处理: city.png
  → 调整尺寸: 3840×2160 → 1920×1080
  → 压缩完成: 1876.4KB → 421.3KB (减少 77.5%)

[3/4] 处理: mountain.jpeg
  → 图片尺寸已经合适 (1920×1080)，跳过调整
  → 压缩完成: 856.7KB → 395.2KB (减少 53.9%)

[4/4] 处理: ocean.webp
  → 调整尺寸: 2560×1440 → 1620×1080
  → 压缩完成: 1234.5KB → 412.8KB (减少 66.6%)

============================================================
✅ 处理完成! 成功: 4/4
📁 处理后的图片保存在: processed
============================================================
🎉 完成！
============================================================
```

## 🔧 高级用法

### 自定义函数调用

```python
from change_pic import resize_image, compress_image
from PIL import Image

# 处理单张图片
compress_image(
    'input.jpg', 
    'output.jpg', 
    max_width=1920, 
    max_height=1080, 
    quality=85
)

# 只调整大小不压缩
img = Image.open('input.jpg')
resized = resize_image(img, max_width=1920, max_height=1080)
resized.save('output.jpg')
```

### 批量处理多个目录

```python
from change_pic import batch_process

# 处理多个目录
directories = ['photos1', 'photos2', 'photos3']
for dir in directories:
    batch_process(input_dir=dir, output_dir=f'{dir}_processed')
```

## 📐 宽高比说明

脚本会**自动保持原图宽高比**，不会变形。

### 示例

设置 `MAX_WIDTH=1920, MAX_HEIGHT=1080`：

| 原始尺寸 | 输出尺寸 | 说明 |
|---------|---------|------|
| 4000×3000 (4:3) | 1440×1080 | 按高度限制 |
| 3840×2160 (16:9) | 1920×1080 | 正好匹配 |
| 2000×1000 (2:1) | 1920×960 | 按宽度限制 |
| 1000×2000 (1:2) | 540×1080 | 按高度限制 |
| 1600×900 (16:9) | 1600×900 | 小于限制，不调整 |

## ⚠️ 注意事项

1. **备份原图** - 虽然脚本不会覆盖原图，但建议先备份
2. **格式支持** - 支持 `.jpg`, `.jpeg`, `.png`, `.webp`, `.bmp`
3. **透明背景** - PNG 透明背景会转为白色
4. **不会放大** - 如果图片已经小于目标尺寸，不会放大
5. **内存使用** - 处理超大图片时可能占用较多内存

## 🐛 常见问题

### Q: 为什么输出文件还是很大？
A: 可以降低 `QUALITY` 参数（如 75 或 60）

### Q: 图片质量下降明显怎么办？
A: 提高 `QUALITY` 参数（如 90 或 95）

### Q: 可以保留 PNG 格式吗？
A: 可以修改代码，将 `'JPEG'` 改为 `'PNG'`，去掉 `quality` 参数

### Q: 如何处理子目录中的图片？
A: 修改脚本，使用 `Path.rglob('**/*')` 递归遍历

## 📚 相关资源

- [Pillow 官方文档](https://pillow.readthedocs.io/)
- [图片优化最佳实践](https://web.dev/fast/#optimize-your-images)

---

**提示**: 第一次使用时，建议用少量测试图片试验不同的参数，找到最适合你的配置！












