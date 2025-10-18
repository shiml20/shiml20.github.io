# 快速参考：添加摄影作品

## 🚀 快速开始

### 添加新分类（3 步）

1. **选择颜色**：从 10 种颜色中选一个
   ```
   yellow, purple, blue, orange, green, 
   pink, red, teal, indigo, amber
   ```

2. **准备图片**：放到 `public/images/` 目录

3. **添加代码**：在 `Photography.vue` 中

```javascript
{ 
  id: 5,                          // 唯一 ID
  title: 'Portrait',              // 分类名称
  description: '人像摄影',         // 简短描述
  color: 'pink',                  // 颜色主题
  images: [
    { id: 10, src: '/images/p1.jpg', caption: '照片1' },
    { id: 11, src: '/images/p2.jpg', caption: '照片2' },
  ]
}
```

## 📋 数据模板

### 单张图片的分类
```javascript
{ 
  id: 1, 
  title: 'Sunset', 
  description: '日落', 
  color: 'yellow',
  images: [
    { id: 1, src: '/images/sunset.jpg', caption: '黄昏' }
  ]
}
```

### 多张图片的分类
```javascript
{ 
  id: 2, 
  title: 'City', 
  description: '城市', 
  color: 'purple',
  images: [
    { id: 2, src: '/images/city1.jpg', caption: '夜景' },
    { id: 3, src: '/images/city2.jpg', caption: '街道' },
    { id: 4, src: '/images/city3.jpg', caption: '建筑' }
  ]
}
```

## 🎨 颜色速查

| 主题 | 颜色 | 适合 |
|------|------|------|
| 🟡 温暖 | `yellow` | 日落、秋天 |
| 🟣 科技 | `purple` | 城市、夜景 |
| 🔵 清新 | `blue` | 天空、海洋 |
| 🟠 活力 | `orange` | 热情、美食 |
| 🟢 自然 | `green` | 森林、生机 |
| 🌸 浪漫 | `pink` | 樱花、柔和 |
| 🔴 激情 | `red` | 节日、火焰 |
| 🐚 宁静 | `teal` | 海洋、冰雪 |
| 💜 梦幻 | `indigo` | 神秘、夜空 |
| 🟨 温馨 | `amber` | 金秋、丰收 |

## ⚡ 关键点

### ID 规则
- 每个分类的 `id` 必须唯一（1-10）
- 每张图片的 `id` 必须唯一（1-∞）
- 建议按顺序递增

### 文件路径
```javascript
// 使用占位图（临时）
src: 'https://picsum.photos/600/400?random=1'

// 使用本地图片（正式）
src: '/images/your-photo.jpg'
```

### 文字长度建议
- **title**: 2-10 字
- **description**: 2-8 字
- **caption**: 2-15 字

## 🎯 最大容量

- **分类数量**: 最多 10 个（推荐 4-8 个）
- **每分类图片**: 无限制（推荐 2-8 张）
- **总图片数**: 建议不超过 50 张

## 📱 布局预览

```
桌面（> 992px）：
┌──┐ ┌──┐ ┌──┐ ┌──┐ ┌──┐
┌──┐ ┌──┐ ┌──┐ ┌──┐ ┌──┐

平板（< 992px）：
┌──┐ ┌──┐ ┌──┐ ┌──┐
┌──┐ ┌──┐ ┌──┐ ┌──┐

手机（< 480px）：
┌────┐ ┌────┐
┌────┐ ┌────┐
┌────┐ ┌────┐
```

## 🔍 示例配置

### 4 个分类（推荐新手）
```javascript
categories: [
  { id: 1, title: 'Sunset', color: 'yellow', ... },
  { id: 2, title: 'City', color: 'purple', ... },
  { id: 3, title: 'Nature', color: 'green', ... },
  { id: 4, title: 'Ocean', color: 'blue', ... },
]
```

### 8 个分类（推荐进阶）
```javascript
categories: [
  { id: 1, title: 'Sunset', color: 'yellow', ... },
  { id: 2, title: 'City', color: 'purple', ... },
  { id: 3, title: 'Nature', color: 'green', ... },
  { id: 4, title: 'Ocean', color: 'blue', ... },
  { id: 5, title: 'Portrait', color: 'pink', ... },
  { id: 6, title: 'Food', color: 'orange', ... },
  { id: 7, title: 'Street', color: 'red', ... },
  { id: 8, title: 'Travel', color: 'teal', ... },
]
```

### 10 个分类（最大容量）
```javascript
categories: [
  // 上面 8 个 +
  { id: 9, title: 'B&W', color: 'indigo', ... },
  { id: 10, title: 'Abstract', color: 'amber', ... },
]
```

## ✅ 检查清单

添加新分类前检查：
- [ ] ID 是否唯一
- [ ] 颜色是否选择正确
- [ ] 图片路径是否正确
- [ ] 所有字段是否填写
- [ ] 图片文件是否存在

## 🆘 常见问题

**Q: 可以超过 10 个分类吗？**  
A: 可以，但会影响布局美观，建议最多 10 个。

**Q: 一个分类只有 1 张图可以吗？**  
A: 完全可以，不会显示导航按钮。

**Q: 如何修改便利贴顺序？**  
A: 调整 categories 数组中对象的顺序。

**Q: 可以使用在线图片吗？**  
A: 可以，直接用完整的 URL。

**Q: 如何临时隐藏某个分类？**  
A: 注释掉或删除对应的对象。

---

**保存此文件以便快速查阅！** 📌
