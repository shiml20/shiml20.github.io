# 摄影作品展示指南

## 📸 组件说明

摄影作品展示是一个**独立的模块**，位于主内容区域的最底部（所有 sections 之后），采用**便利贴风格**的交互设计，展示你的摄影作品。

## 📂 文件位置

```
src/components/sections/Photography.vue  # 摄影作品组件
```

在 `Main.vue` 中作为独立模块引入，放在 content-area 的最后。

## 🎨 设计特点

### 1. 便利贴风格标签
- 横向排列的彩色便利贴卡片
- 每个便利贴显示：
  - 编号（右上角圆形徽章）
  - 标题（粗体文字）
  - 描述（小字说明）
- 4 种不同颜色渐变：
  - 黄色系（#fef9c3 → #fde68a）
  - 紫色系（#ddd6fe → #c4b5fd）
  - 蓝色系（#bfdbfe → #93c5fd）
  - 橙色系（#fed7aa → #fdba74）
- 轻微旋转效果（-2deg / +2deg 交替）

### 2. 交互体验
- **默认状态**：便利贴轻微旋转，悬停时抬起
- **点击选中**：
  - 便利贴变为紫色主题色
  - 文字变为白色
  - 紫色描边高亮
  - 下方展开显示对应照片
- **再次点击**：收起照片
- **点击其他**：切换到新照片

### 3. 图片展示
- 照片在便利贴下方居中展开
- 最大宽度 800px，自适应高度
- 带有圆角和阴影效果
- 底部显示标题和描述信息
- 淡入淡出动画（0.4s）

## 📝 如何修改

## 📁 准备图片

### 1. 图片位置
在项目的 `public/images/` 目录下放置你的摄影作品：

```
public/
  └── images/
      ├── photo1.jpg
      ├── photo2.jpg
      ├── photo3.jpg
      └── photo4.jpg
```

### 2. 图片规格建议
- **尺寸**：建议宽度 600-800px，高度 400-600px
- **比例**：16:9 或 4:3 均可
- **格式**：JPG, PNG, WebP
- **大小**：建议每张 < 500KB（经过压缩）

### 3. 修改照片信息

在 `src/components/sections/Photography.vue` 的 `data()` 中修改 `photos` 数组：

```javascript
photos: [
  { 
    id: 1, 
    src: '/images/your-photo1.jpg', 
    title: '你的标题1',
    description: '这里可以写一些关于这张照片的描述'
  },
  { 
    id: 2, 
    src: '/images/your-photo2.jpg', 
    title: '你的标题2',
    description: '照片的拍摄地点、时间或故事'
  },
  // 可以添加更多照片
]
```

**注意**：现在每张照片需要包含：
- `id`：唯一标识
- `src`：图片路径
- `title`：便利贴上显示的标题
- `description`：便利贴上的描述文字（可自由编辑）

## 🎯 自定义配置

所有配置都在 `src/components/sections/Photography.vue` 文件中。

### 修改便利贴数量
只需在 `photos` 数组中添加或删除项目即可，便利贴会自动适配颜色。

### 修改便利贴颜色
在样式中找到对应的选择器：
```css
.sticky-note {
  background: linear-gradient(135deg, #fef9c3 0%, #fde68a 100%);
}

.sticky-note:nth-child(even) {
  background: linear-gradient(135deg, #ddd6fe 0%, #c4b5fd 100%);
}

.sticky-note:nth-child(3n) {
  background: linear-gradient(135deg, #bfdbfe 0%, #93c5fd 100%);
}

.sticky-note:nth-child(4n) {
  background: linear-gradient(135deg, #fed7aa 0%, #fdba74 100%);
}
```

### 修改便利贴尺寸
```css
.sticky-note {
  width: 180px;   /* 宽度 */
  height: 160px;  /* 高度 */
}
```

### 修改旋转角度
```css
.sticky-note {
  transform: rotate(-2deg);  /* 修改旋转角度 */
}

.sticky-note:nth-child(even) {
  transform: rotate(2deg);   /* 偶数项旋转方向 */
}
```

### 修改图片展示区域
```css
.photo-frame {
  max-width: 800px;  /* 照片最大宽度 */
}
```

### 修改主题色
组件会自动使用项目的 CSS 变量。选中的便利贴使用主题紫色：
```css
.sticky-note.active {
  background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-hover) 100%);
}
```

## 🎨 样式定制

### 改变便利贴阴影
```css
.sticky-note:hover {
  box-shadow: 
    0 12px 24px rgba(167, 139, 250, 0.2),
    0 4px 8px rgba(0, 0, 0, 0.1);
}
```

### 改变选中状态边框
```css
.sticky-note.active {
  box-shadow: 
    0 0 0 3px var(--primary-color),  /* 边框宽度和颜色 */
    0 12px 24px rgba(167, 139, 250, 0.3);
}
```

### 改变动画速度
```css
.sticky-note {
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);  /* 修改 0.3s */
}

.fade-enter-active, .fade-leave-active {
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);  /* 修改 0.4s */
}
```

## 📱 响应式设计

组件在不同屏幕尺寸下会自动调整：
- **桌面端（> 992px）**：便利贴 180×160px，横向排列
- **平板端（< 992px）**：便利贴 160×140px
- **移动端（< 768px）**：便利贴 140×130px，字体缩小
- **小屏幕（< 480px）**：便利贴两列布局，宽度自适应

## 🚀 性能优化建议

1. **压缩图片**：使用 TinyPNG 或 ImageOptim 压缩图片
2. **使用 WebP**：现代浏览器支持 WebP 格式，体积更小
3. **懒加载**：如果照片很多，可以添加懒加载
4. **适当数量**：建议展示 4-6 张照片，避免过多

## 💡 扩展想法

### 1. 添加更多便利贴颜色
可以定义更多颜色变体：
```css
.sticky-note:nth-child(5n) {
  background: linear-gradient(135deg, #bbf7d0 0%, #86efac 100%);
}
```

### 2. 添加手写字体
给便利贴添加手写风格：
```css
.note-title {
  font-family: 'Caveat', 'Patrick Hand', cursive;
}
```

### 3. 添加图钉效果
在便利贴顶部添加图钉装饰

### 4. 添加翻页效果
多张照片时可以添加左右翻页按钮

### 5. 连接相册页面
点击照片可以跳转到完整的相册展示页

## ✨ 效果预览

**便利贴展示**：
- 4 张彩色便利贴横向排列
- 每张便利贴轻微旋转（交替方向）
- 显示编号、标题和描述

**交互效果**：
- 鼠标悬停：便利贴抬起，旋转归零
- 点击选中：便利贴变紫色，文字变白色
- 照片展开：下方淡入显示对应照片
- 再次点击：照片收起
- 切换照片：平滑过渡动画

**设计亮点**：
- ✅ 便利贴风格，亲和力强
- ✅ 可自由编辑标题和描述
- ✅ 图片不会跳动，固定展示区域
- ✅ 点击式交互，用户可控
- ✅ 彩色渐变，视觉丰富

## 🎊 恭喜！

摄影作品展示组件已经成功添加到左侧边栏！赶快上传你的精美摄影作品吧！
