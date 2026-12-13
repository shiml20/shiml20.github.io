# 个人主页综合指南

## 项目概述

这是 Minglei Shi / Serry（史明磊）的[个人学术主页](https://shiml20.github.io/)。[博客](https://shiml20.github.io/myblog/)是独立项目，更新主页不需要修改博客。

更新文字或条目请从 [`src/content/`](src/content/) 开始，具体见[内容自定义](#内容自定义)。页面标题和搜索摘要另见 [`index.html`](index.html)。

## 技术栈

- Vue 3
- Vite
- Element Plus
- 现代 CSS（渐变背景、平滑动画）

## 快速开始

### 1. 安装依赖
```bash
npm install
```

### 2. 图片资源
现有图片已随仓库提供。新头像和论文缩略图放在 `public/images/`，摄影作品放在 `public/images/photography/`。引用时省略 `public`，例如 `./images/evogui_method.png`。

### 3. 运行开发服务器
```bash
npm run dev
```
访问 `http://localhost:5173`

### 4. 生产构建
```bash
npm run build
```

### 5. 预览生产构建
```bash
npm run preview
```

## 项目结构

```
shiml20.github.io/
├── public/
│   └── images/          # 图片资源
├── src/
│   ├── content/         # 七个栏目对应的文案与列表
│   ├── components/
│   │   ├── sections/    # 页面区块组件
│   │   └── Main.vue     # 主布局组件
│   ├── App.vue          # 根组件（全局样式）
│   └── main.js          # 应用入口
├── index.html           # HTML 模板
├── package.json         # 依赖配置
└── vite.config.js       # Vite 配置
```

## 内容自定义

### 按页面顺序维护
- [About](src/content/profile.html)：个人简介、研究方向、联系方式、博客链接和头像。修改联系方式时同步检查链接、提示文字和复制按钮。
- [News](src/content/news.js)：在 `newsItems` 开头增加动态，日期格式为 `YYYY-MM`。
- [Publications](src/content/publications.js)：`publications` 中每项包含题名、作者、发表信息、缩略图、项目页、相关链接和简介。标题链接取自 `projectPage`，下方按钮取自 `links`。
- [Experience](src/content/experience.js)：在 `experiences` 中维护团队、职位、时间和地点。
- [Honors & Awards](src/content/awards.js)：`scholarships` 为奖学金，`otherAwards` 为其他荣誉。
- [Miscellaneous](src/content/miscellaneous.html)：审稿、学生工作、兴趣及社会实践。
- [Photography](src/content/photography.js)：在 `categories` 中维护相册及其 `images`，分类 ID 使用不重复的正整数，每组内的图片 ID 不能重复。

两个 HTML 文件是 Vue 模板，保留其中的指令和绑定。列表按文件内顺序显示，不自动排序。动态正文、论文作者和奖学金标题会按 HTML 渲染，只填写自己核对过的内容。

### 导航菜单
增删或调整栏目顺序时，同步更新 [`Main.vue`](src/components/Main.vue) 的 `navItems` 数组和模板里的组件顺序。每个导航项的 `id` 必须与对应的 `section` 一致。

## 主题定制

### CSS 变量系统
主题颜色统一在 `/src/styles/theme.css` 中管理：

```css
:root {
  --primary-color: #a78bfa;        /* 主色调 */
  --primary-hover: #8b5cf6;        /* hover 状态 */
  --text-primary: #3b2c5f;         /* 标题颜色 */
  --text-body: #4c4464;            /* 正文颜色 */
  --bg-gradient-start: #f5f3ff;    /* 背景渐变起点 */
  --bg-gradient-end: #ede9fe;      /* 背景渐变终点 */
}
```

### 快速切换主题

**蓝色主题**：
```css
--primary-color: #3b82f6;
--primary-hover: #2563eb;
--bg-gradient-start: #eff6ff;
--bg-gradient-end: #dbeafe;
```

**绿色主题**：
```css
--primary-color: #10b981;
--primary-hover: #059669;
--bg-gradient-start: #f0fdf4;
--bg-gradient-end: #dcfce7;
```

**粉色主题**：
```css
--primary-color: #ec4899;
--primary-hover: #db2777;
--bg-gradient-start: #fdf2f8;
--bg-gradient-end: #fce7f3;
```

## 摄影作品组件

### 组件位置
相册数据在 `src/content/photography.js`，展示及键盘交互在 `src/components/sections/Photography.vue`。

### 核心功能（v3.1）
- 支持最多 10 个便利贴分类
- 每个分类可包含多张图片
- Grid 响应式多行布局
- 10 种预设颜色主题
- 左右箭头导航 + 缩略图快速切换
- 图片索引指示器（1/3）

### 数据结构示例
```javascript
export const categories = [
  { 
    id: 1, 
    title: 'Sunset', 
    description: '日落时分', 
    color: 'yellow',
    images: [
      { id: 1, src: '/images/sunset1.jpg', caption: '黄昏海滩' },
      { id: 2, src: '/images/sunset2.jpg', caption: '城市日落' },
    ]
  },
]
```

### 10 种颜色主题
| 颜色 | 渐变色 | 适合主题 |
|------|--------|---------|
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

### 便利贴设计（v3.1）
- 顶部徽章条显示 "X PHOTOS"
- 标题和描述居中显示
- 选中状态：紫色渐变背景 + 白色文字
- 顶部徽章有虚线分隔效果

### 用户交互
- **默认状态**：便利贴轻微旋转
- **鼠标悬停**：便利贴抬起，旋转归零
- **点击选中**：便利贴变为紫色，展开第一张图片
- **再次点击**：收起图片
- **图片浏览**：左右箭头切换，缩略图快速跳转

## 部署到 GitHub Pages

主页发布在域名根路径，`vite.config.js` 的 `base` 保持为 `/`。

1. 本地运行 `npm run build` 和 `npm run preview`。确认新增的 `src/content/` 文件和图片都被 Git 跟踪。
2. 推送 `main` 后，[CI 工作流](.github/workflows/ci.yml) 构建 `dist/` 并将产物推送到 `gh-pages` 分支。不要手动编辑产物分支。
3. 在 [Pages 设置](https://github.com/shiml20/shiml20.github.io/settings/pages) 核对发布源：`Deploy from a branch` → `gh-pages` → `/(root)`。这是当前工作流需要的配置，不代表线上已启用。
4. 在 [Actions](https://github.com/shiml20/shiml20.github.io/actions) 分别确认 CI 和 Pages 发布结果。CI 成功写入分支不等于站点已上线。若首页返回 `Site not found`，先查发布源和最新 Pages 部署，再排查具体资源。

## 评论功能配置

### 部署云函数
推荐使用 [Vercel](https://twikoo.js.org/backend.html#vercel-%E9%83%A8%E7%BD%B2) 部署 twikoo 云函数。

### 配置评论组件
编辑 `src/components/sections/Comment.vue`：
```javascript
envId: 'https://<YOUR WEBSITE LINK>.vercel.app',  // Vercel 环境地址
region: '',                                           // Vercel 留空
lang: 'zh-CN',                                        // 语言
```

## 快速命令参考

```bash
# 安装依赖
npm install

# 运行开发服务器
npm run dev

# 生产构建
npm run build

# 预览生产构建
npm run preview

# 按已有锁文件重装依赖
npm ci
```

## 故障排除

### 图片不显示
- 检查图片是否在 `/public/images/` 目录
- 确认文件名完全匹配（区分大小写）
- 清除浏览器缓存

### 构建错误
- 运行 `npm install` 确保所有依赖已安装
- 检查控制台的具体错误信息
- 验证所有 `.vue` 文件中的 import 语句

### 样式问题
- 使用浏览器 DevTools 检查 CSS 冲突
- 确保样式标签有 `scoped` 属性（如果需要组件隔离）
- 清除浏览器缓存并硬刷新（Mac: Cmd+Shift+R）

### 导航不工作
- 验证模板中的 section ID 与 `navItems` 中的 `href` 值匹配
- 检查所有 section 组件是否在 `Main.vue` 中导入

## 最佳实践

1. **先本地测试**：构建前始终用 `npm run dev` 测试更改
2. **频繁提交**：使用 git 跟踪更改，必要时回滚
3. **移动端响应式**：在不同屏幕尺寸上测试网站
4. **图片优化**：添加图片前先压缩以减少加载时间
5. **浏览器测试**：在 Chrome、Firefox 和 Safari 中检查网站
