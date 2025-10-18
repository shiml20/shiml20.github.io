# 主题颜色修改指南

## 📍 当前颜色配置位置

### 方法一：使用 CSS 变量（推荐✅）

已创建统一的主题配置文件：
```
/src/styles/theme.css
```

在这个文件中修改 `:root` 下的变量值，即可全局生效。

**主要颜色变量：**
```css
--primary-color: #a78bfa;        /* 主色调 */
--primary-hover: #8b5cf6;        /* hover状态 */
--text-primary: #3b2c5f;         /* 标题颜色 */
--text-body: #4c4464;            /* 正文颜色 */
```

### 方法二：直接修改各个组件（不推荐）

如果不使用 CSS 变量，需要在以下文件中分别修改：

1. **全局样式**
   - `/src/App.vue` - `<style>` 标签内

2. **各组件样式**
   - `/src/components/sections/Profile.vue`
   - `/src/components/sections/News.vue`
   - `/src/components/sections/Publications.vue`
   - `/src/components/sections/Awards.vue`
   - `/src/components/sections/Experience.vue`
   - `/src/components/sections/Miscellaneous.vue`

## 🎨 快速切换主题

### 1. 切换到蓝色主题
在 `theme.css` 中修改：
```css
:root {
  --primary-color: #3b82f6;
  --primary-hover: #2563eb;
  --bg-gradient-start: #eff6ff;
  --bg-gradient-end: #dbeafe;
  --text-primary: #1e40af;
}
```

### 2. 切换到绿色主题
```css
:root {
  --primary-color: #10b981;
  --primary-hover: #059669;
  --bg-gradient-start: #f0fdf4;
  --bg-gradient-end: #dcfce7;
  --text-primary: #065f46;
}
```

### 3. 切换到粉色主题
```css
:root {
  --primary-color: #ec4899;
  --primary-hover: #db2777;
  --bg-gradient-start: #fdf2f8;
  --bg-gradient-end: #fce7f3;
  --text-primary: #9f1239;
}
```

## 📝 如何应用 CSS 变量

在组件的样式中，将硬编码的颜色值替换为变量：

**修改前：**
```css
.card {
  background: #ffffff;
  border: 1px solid #ede9fe;
  box-shadow: 0 2px 8px rgba(167, 139, 250, 0.12);
}

.card:hover {
  border-color: #a78bfa;
}
```

**修改后：**
```css
.card {
  background: var(--bg-card);
  border: 1px solid var(--border-medium);
  box-shadow: var(--shadow-sm);
}

.card:hover {
  border-color: var(--border-active);
}
```

## 🔍 颜色对照表

当前淡紫色主题的颜色值：

| 用途 | 颜色代码 | CSS 变量 |
|------|---------|----------|
| 主色调 | #a78bfa | --primary-color |
| hover状态 | #8b5cf6 | --primary-hover |
| 背景渐变起点 | #f5f3ff | --bg-gradient-start |
| 背景渐变终点 | #ede9fe | --bg-gradient-end |
| 标题颜色 | #3b2c5f | --text-primary |
| 正文颜色 | #4c4464 | --text-body |
| 次要文字 | #6b5c7a | --text-secondary |
| 卡片背景 | #ffffff | --bg-card |
| 边框颜色 | #ede9fe | --border-medium |
| 激活边框 | #a78bfa | --border-active |

## 💡 最佳实践

1. **统一使用 CSS 变量**：在 `theme.css` 中定义所有颜色
2. **组件中引用变量**：使用 `var(--variable-name)` 而不是硬编码颜色
3. **保持一致性**：确保所有组件都使用相同的变量名
4. **注释清晰**：在修改时添加注释说明用途

## 🚀 下一步

如果需要将现有组件全部迁移到使用 CSS 变量，可以逐个修改组件样式文件，将硬编码的颜色值替换为对应的 CSS 变量。
