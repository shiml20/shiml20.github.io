# 摄影作品组件完整指南 v3.0

## 🎯 核心功能

### ✨ 新特性（v3.0）
- ✅ 支持**最多 10 个便利贴分类**
- ✅ 每个分类可以包含**多张图片**
- ✅ 自动多行布局（Grid 响应式）
- ✅ 10 种预设颜色主题
- ✅ 图片计数显示
- ✅ 左右箭头导航
- ✅ 缩略图快速切换
- ✅ 图片索引指示器（1/3）

## 📋 数据结构

### 完整示例

```javascript
categories: [
  { 
    id: 1,                    // 唯一标识
    title: 'Sunset',          // 分类标题（便利贴上显示）
    description: '日落时分',  // 分类描述
    color: 'yellow',          // 便利贴颜色主题
    images: [                 // 该分类下的所有图片
      { 
        id: 1, 
        src: 'https://picsum.photos/600/400?random=1', 
        caption: '黄昏海滩'    // 图片标题
      },
      { 
        id: 2, 
        src: 'https://picsum.photos/600/400?random=2', 
        caption: '城市日落' 
      },
    ]
  },
  { 
    id: 2, 
    title: 'City',
    description: '城市风光',
    color: 'purple',
    images: [
      { id: 3, src: '...', caption: '夜景灯光' },
      { id: 4, src: '...', caption: '街道' },
      { id: 5, src: '...', caption: '建筑' },
    ]
  },
  // 可以继续添加更多分类...
]
```

## 🎨 10 种颜色主题

| 颜色名 | 渐变色 | 适合主题 |
|--------|--------|---------|
| `yellow` | #fef9c3 → #fde68a | 日落、秋天、温暖 |
| `purple` | #ddd6fe → #c4b5fd | 城市、夜景、科技 |
| `blue` | #bfdbfe → #93c5fd | 天空、海洋、清新 |
| `orange` | #fed7aa → #fdba74 | 活力、热情、美食 |
| `green` | #bbf7d0 → #86efac | 自然、森林、生机 |
| `pink` | #fbcfe8 → #f9a8d4 | 樱花、浪漫、柔和 |
| `red` | #fecaca → #fca5a5 | 激情、节日、火焰 |
| `teal` | #99f6e4 → #5eead4 | 海洋、冰雪、宁静 |
| `indigo` | #c7d2fe → #a5b4fc | 梦幻、神秘、夜空 |
| `amber` | #fde68a → #fcd34d | 金秋、丰收、温馨 |

## 📝 如何使用

### 1. 添加新的分类

在 `Photography.vue` 中的 `categories` 数组添加：

```javascript
{ 
  id: 5,                      // 确保 id 唯一
  title: 'Portrait',          // 分类名称
  description: '人像摄影',     // 简短描述
  color: 'pink',              // 选择上面的颜色之一
  images: [
    { 
      id: 10, 
      src: '/images/portrait1.jpg', 
      caption: '城市街头' 
    },
    { 
      id: 11, 
      src: '/images/portrait2.jpg', 
      caption: '自然光人像' 
    },
  ]
}
```

### 2. 添加图片到现有分类

找到对应的分类，在 `images` 数组中添加：

```javascript
{
  id: 12,                           // 确保 id 在所有图片中唯一
  src: '/images/new-photo.jpg',     // 图片路径
  caption: '新添加的照片'            // 图片说明
}
```

### 3. 修改便利贴颜色

更改分类的 `color` 属性：

```javascript
{ 
  id: 1, 
  title: 'Sunset',
  color: 'amber',  // ← 改成其他颜色
  // ...
}
```

## 🖱️ 用户交互

### 便利贴交互
1. **默认状态**：所有便利贴横向/多行排列，轻微旋转
2. **鼠标悬停**：便利贴抬起，旋转归零
3. **点击选中**：
   - 便利贴变为紫色主题
   - 文字变白色
   - 下方展开第一张图片
4. **再次点击**：收起图片

### 图片浏览
- **左右箭头**：切换到上一张/下一张（仅多张图片时显示）
- **缩略图**：点击快速跳转到指定图片
- **图片计数**：显示当前第几张/共几张

## 🎯 布局说明

### Grid 响应式布局

```css
/* 自动填充，每个便利贴至少 160px */
grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
```

#### 不同数量的表现

- **1-5 个**：单行居中排列
- **6-10 个**：自动换行，2 行显示
- **更多**：继续多行显示（建议最多 10 个）

#### 示例

```
4 个便利贴：
┌────┐ ┌────┐ ┌────┐ ┌────┐

8 个便利贴：
┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐
┌────┐ ┌────┐ ┌────┐

10 个便利贴：
┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐
┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐
```

## 📱 响应式设计

| 屏幕尺寸 | 便利贴大小 | 列数 | 布局 |
|---------|-----------|------|------|
| > 992px | 160×150px | 自动填充 | Grid |
| < 992px | 140×130px | 自动填充 | Grid |
| < 768px | 130×120px | 自动填充 | Grid |
| < 480px | 100%宽度 | 固定 2 列 | Grid |

## 🎨 自定义样式

### 修改便利贴尺寸

```css
.sticky-note {
  width: 160px;   /* 宽度 */
  height: 150px;  /* 高度 */
}
```

### 添加新颜色主题

```css
.sticky-note.color-lime {
  background: linear-gradient(135deg, #d9f99d 0%, #bef264 100%);
}
```

然后在数据中使用：
```javascript
{ color: 'lime', ... }
```

### 修改 Grid 列数

```css
/* 固定 5 列 */
.sticky-notes {
  grid-template-columns: repeat(5, 1fr);
}

/* 每列最小 200px */
.sticky-notes {
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
}
```

### 修改导航按钮样式

```css
.nav-btn {
  width: 48px;           /* 按钮大小 */
  height: 48px;
  background: rgba(255, 255, 255, 0.9);  /* 背景色 */
}

.prev-btn {
  left: 16px;            /* 左边距 */
}
```

## 💡 最佳实践

### 1. 分类规划

建议按主题分类：
- 风景摄影（Nature）
- 城市建筑（City）
- 人像摄影（Portrait）
- 街拍纪实（Street）
- 美食摄影（Food）
- 旅行记录（Travel）
- 黑白摄影（B&W）
- 抽象艺术（Abstract）

### 2. 图片数量建议

- **每个分类**：2-8 张图片
- **单张照片**：也完全可以，不会显示导航
- **大量照片**：建议分多个子分类

### 3. 便利贴标题

- 简短精炼（1-10 个字）
- 突出主题
- 使用英文或中文都可以

### 4. 便利贴描述

- 1-2 行文字
- 补充说明主题
- 可以是时间、地点、心情

### 5. 图片 Caption

- 具体到单张照片
- 可以是拍摄地点、时间
- 讲述照片背后的故事

### 6. 颜色搭配

- 相似主题用同色系
- 对比主题用对比色
- 整体保持协调

## 🔧 高级功能

### 计算属性说明

```javascript
// 获取当前选中分类的所有图片
selectedImages() {
  const category = this.categories.find(c => c.id === this.selectedCategory)
  return category ? category.images : []
}

// 获取当前显示的图片
currentImage() {
  return this.selectedImages[this.currentImageIndex] || null
}

// 判断是否有多张图片（控制导航显示）
hasMultipleImages() {
  return this.selectedImages.length > 1
}
```

### 方法说明

```javascript
// 选择/取消分类
selectCategory(categoryId) {
  if (this.selectedCategory === categoryId) {
    this.selectedCategory = null  // 再次点击，收起
  } else {
    this.selectedCategory = categoryId
    this.currentImageIndex = 0    // 重置到第一张
  }
}

// 下一张图片
nextImage() {
  if (this.currentImageIndex < this.selectedImages.length - 1) {
    this.currentImageIndex++
  }
}

// 上一张图片
prevImage() {
  if (this.currentImageIndex > 0) {
    this.currentImageIndex--
  }
}
```

## 🎯 完整示例

### 添加 10 个分类

```javascript
categories: [
  { id: 1, title: 'Sunset', description: '日落', color: 'yellow', images: [...] },
  { id: 2, title: 'City', description: '城市', color: 'purple', images: [...] },
  { id: 3, title: 'Nature', description: '自然', color: 'green', images: [...] },
  { id: 4, title: 'Ocean', description: '海洋', color: 'blue', images: [...] },
  { id: 5, title: 'Portrait', description: '人像', color: 'pink', images: [...] },
  { id: 6, title: 'Food', description: '美食', color: 'orange', images: [...] },
  { id: 7, title: 'Street', description: '街拍', color: 'red', images: [...] },
  { id: 8, title: 'Travel', description: '旅行', color: 'teal', images: [...] },
  { id: 9, title: 'B&W', description: '黑白', color: 'indigo', images: [...] },
  { id: 10, title: 'Abstract', description: '抽象', color: 'amber', images: [...] },
]
```

## 📊 功能对比

| 特性 | v2.0 | v3.0 ✨ |
|------|------|---------|
| 便利贴数量 | 固定 4 个 | 最多 10 个 |
| 每个分类图片数 | 1 张 | 多张（无限制） |
| 布局方式 | Flexbox | Grid 响应式 |
| 多行支持 | ❌ | ✅ |
| 图片导航 | ❌ | ✅ 箭头+缩略图 |
| 图片计数 | ❌ | ✅ 显示数量 |
| 颜色主题 | 4 种 | 10 种 |
| 适应性 | 中 | ⭐⭐⭐⭐⭐ |

## 🎊 总结

v3.0 版本完全满足你的需求：
- ✅ 支持最多 10 个便利贴
- ✅ 每个便利贴是一个分类
- ✅ 每个分类下可以有多张图片
- ✅ 自动多行布局（Grid）
- ✅ 图片导航和切换功能完善
- ✅ 响应式设计完美支持
- ✅ 易于扩展和维护

---

**版本**: v3.0  
**更新时间**: 2025-01-19  
**状态**: ✅ 完成并测试通过
