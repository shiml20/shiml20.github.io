# 文件批量重命名使用指南

## 📋 功能特性

✅ **按序号重命名** - photo_01.jpg, photo_02.jpg, photo_03.jpg...
✅ **添加前缀** - IMG_原文件名.jpg
✅ **添加后缀** - 原文件名_compressed.jpg
✅ **替换文字** - 将文件名中的特定文字替换
✅ **移除空格** - My Photo.jpg → My_Photo.jpg
✅ **扩展名转小写** - .JPG → .jpg
✅ **按分类重命名** - 摄影作品分类命名

## 🚀 使用方法

### 方式一：交互式菜单（推荐新手）

```bash
cd /Users/shiml20/Documents/code/cv/public/images/photography
python rename_files.py
```

会出现菜单，根据提示选择操作即可。

### 方式二：命令行快速模式（高级用户）

#### 1. 按序号重命名

```bash
# 基本用法：photo_01.jpg, photo_02.jpg...
python rename_files.py number

# 自定义前缀、起始序号、位数
python rename_files.py number sunset 1 2
# 结果: sunset_01.jpg, sunset_02.jpg...

python rename_files.py number photo 10 3
# 结果: photo_010.jpg, photo_011.jpg...
```

#### 2. 添加前缀

```bash
# 添加前缀 IMG_
python rename_files.py prefix IMG
# photo.jpg → IMG_photo.jpg
```

#### 3. 添加后缀

```bash
# 添加后缀 _compressed
python rename_files.py suffix _compressed
# photo.jpg → photo_compressed.jpg

# 自定义后缀
python rename_files.py suffix _edited
# photo.jpg → photo_edited.jpg
```

#### 4. 替换文字

```bash
# 将 IMG 替换为 Photo
python rename_files.py replace IMG Photo
# IMG_1234.jpg → Photo_1234.jpg

# 删除某些文字（替换为空）
python rename_files.py replace _old ""
# photo_old.jpg → photo.jpg
```

#### 5. 移除空格

```bash
# 用下划线替换空格
python rename_files.py spaces _
# My Photo 1.jpg → My_Photo_1.jpg

# 用短横线替换
python rename_files.py spaces -
# My Photo 1.jpg → My-Photo-1.jpg
```

#### 6. 扩展名转小写

```bash
python rename_files.py lowercase
# photo.JPG → photo.jpg
# image.PNG → image.png
```

## 📚 使用场景

### 场景 1：整理新下载的照片

**问题**：相机拍摄的照片名称混乱（DSC_1234.JPG, IMG_5678.JPG...）

**解决方案**：
```bash
# 1. 先转小写扩展名
python rename_files.py lowercase

# 2. 按序号重命名
python rename_files.py number photo 1 3
# 结果: photo_001.jpg, photo_002.jpg, photo_003.jpg...
```

### 场景 2：按拍摄主题分类

**问题**：有 10 张照片，前 4 张是日落，中间 3 张是城市，后 3 张是自然风光

**解决方案（交互式）**：
```bash
python rename_files.py
# 选择 7（按分类重命名）
# 输入: sunset:4,city:3,nature:3
```

**结果**：
```
原文件          → 新文件
DSC_1234.jpg   → sunset_01.jpg
DSC_1235.jpg   → sunset_02.jpg
DSC_1236.jpg   → sunset_03.jpg
DSC_1237.jpg   → sunset_04.jpg
IMG_5678.jpg   → city_01.jpg
IMG_5679.jpg   → city_02.jpg
IMG_5680.jpg   → city_03.jpg
P1020304.jpg   → nature_01.jpg
P1020305.jpg   → nature_02.jpg
P1020306.jpg   → nature_03.jpg
```

### 场景 3：处理后的图片添加标记

**问题**：处理过的图片需要与原图区分

**解决方案**：
```bash
# 添加后缀 _edited
python rename_files.py suffix _edited
# photo.jpg → photo_edited.jpg
```

### 场景 4：文件名有空格或特殊字符

**问题**：My Photo 1.jpg, My Photo 2.jpg（空格在网页中可能有问题）

**解决方案**：
```bash
# 移除空格
python rename_files.py spaces _
# My Photo 1.jpg → My_Photo_1.jpg
```

### 场景 5：统一文件名风格

**问题**：部分是 IMG_，部分是 DSC_，想统一为 Photo_

**解决方案**：
```bash
# 先替换 IMG
python rename_files.py replace IMG Photo

# 再替换 DSC
python rename_files.py replace DSC Photo
```

## ⚙️ 高级用法

### 在 Python 脚本中调用

```python
from rename_files import rename_with_numbers, add_prefix, rename_by_category

# 按序号重命名
rename_with_numbers(prefix="sunset", start_number=1, padding=2)

# 添加前缀
add_prefix(prefix="IMG")

# 按分类重命名
categories = {
    'sunset': 4,
    'city': 3,
    'nature': 3
}
rename_by_category(categories=categories)
```

### 处理指定目录

修改脚本顶部的 `WORK_DIR`：

```python
WORK_DIR = "/path/to/your/photos"
```

或者在函数中指定：

```python
rename_with_numbers(directory="/path/to/your/photos", prefix="photo")
```

## 📊 操作示例对比

| 操作 | 原文件名 | 新文件名 |
|------|---------|---------|
| 按序号 | DSC_1234.jpg | photo_01.jpg |
| 添加前缀 | sunset.jpg | IMG_sunset.jpg |
| 添加后缀 | photo.jpg | photo_edited.jpg |
| 替换文字 | IMG_1234.jpg | Photo_1234.jpg |
| 移除空格 | My Photo.jpg | My_Photo.jpg |
| 转小写 | PHOTO.JPG | PHOTO.jpg |

## ⚠️ 安全提示

1. **预览确认** - 脚本会先显示重命名预览，需要你确认后才执行
2. **备份原文件** - 建议先备份重要文件
3. **冲突处理** - 如果目标文件名已存在，会跳过或添加时间戳
4. **不可撤销** - 重命名后无法自动撤销，请谨慎操作

## 🔧 自定义脚本

### 修改支持的格式

编辑脚本中的 `SUPPORTED_FORMATS`：

```python
SUPPORTED_FORMATS = ('.jpg', '.jpeg', '.png', '.webp', '.bmp', '.gif', '.tiff')
```

### 修改默认工作目录

```python
WORK_DIR = "/Users/shiml20/Documents/code/cv/public/images/photography"
```

## 💡 提示技巧

### 1. 批量操作前先测试

在小范围内测试，确认效果后再处理全部文件。

### 2. 组合使用多个操作

```bash
# 先转小写
python rename_files.py lowercase

# 再移除空格
python rename_files.py spaces _

# 最后按序号重命名
python rename_files.py number photo 1 2
```

### 3. 使用有意义的命名

```bash
# 好的命名
python rename_files.py number beijing_summer_2024 1 3
# beijing_summer_2024_001.jpg

# 不好的命名
python rename_files.py number a 1 1
# a_1.jpg
```

### 4. 记录原文件名

如果需要记录原文件名，可以在重命名前运行：

```bash
ls > filelist.txt
```

## 🐛 常见问题

### Q: 误操作了怎么办？
A: 如果还记得原文件名，可以手动改回，或者从备份恢复。建议操作前先备份。

### Q: 可以撤销操作吗？
A: 脚本本身不支持撤销，建议操作前用 `cp -r . ../backup` 备份。

### Q: 如何只重命名部分文件？
A: 将需要重命名的文件放到单独的文件夹中操作。

### Q: 支持递归处理子目录吗？
A: 当前版本不支持，只处理当前目录。如需此功能可以修改脚本。

## 📝 命令速查表

```bash
# 交互式菜单
python rename_files.py

# 按序号：photo_01, photo_02...
python rename_files.py number photo 1 2

# 添加前缀：IMG_原文件名
python rename_files.py prefix IMG

# 添加后缀：原文件名_edited
python rename_files.py suffix _edited

# 替换文字：IMG → Photo
python rename_files.py replace IMG Photo

# 移除空格：My Photo → My_Photo
python rename_files.py spaces _

# 扩展名转小写：.JPG → .jpg
python rename_files.py lowercase
```

---

需要帮助？查看 `QUICK_START_RENAME.md` 获取快速入门指南！