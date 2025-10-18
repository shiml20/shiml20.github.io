# Personal Homepage Images

Please add the following images to this directory:

## Required Images:

1. **sml.jpg** - Your profile photo
2. **diffmoe.png** - DiffMoE project thumbnail
3. **flowturbo.png** - FlowTurbo project thumbnail  
4. **nmi25.png** - AdaptiveNN project thumbnail
5. **voidage-correction.png** - Voidage correction project thumbnail

## Image Specifications:

- Profile photo (sml.jpg): Square format, recommended 400x400px or higher
- Project thumbnails: Landscape format, recommended 800x600px or similar aspect ratio
- All images should be web-optimized (compressed for fast loading)

## Current Status:

- [ ] sml.jpg
- [ ] diffmoe.png
- [ ] flowturbo.png
- [ ] nmi25.png
- [ ] voidage-correction.png

## Note:

Until you add these images, placeholder images will be displayed. The site is fully functional and you can preview it, but the actual images need to be added for the final version.

---

## 📸 Photography Gallery Images

The photo gallery in the sidebar also needs your photography work images.

### 🎯 Option 1: Use Online Placeholders (Temporary)

Update the `photos` array in `src/components/Main.vue` to use online placeholder services:

```javascript
photos: [
  { 
    id: 1, 
    src: 'https://picsum.photos/600/400?random=1', 
    title: 'Sunset View' 
  },
  { 
    id: 2, 
    src: 'https://picsum.photos/600/400?random=2', 
    title: 'City Lights' 
  },
  { 
    id: 3, 
    src: 'https://picsum.photos/600/400?random=3', 
    title: 'Mountain Peak' 
  },
  { 
    id: 4, 
    src: 'https://picsum.photos/600/400?random=4', 
    title: 'Ocean Wave' 
  },
]
```

### 🎨 Option 2: Add Your Real Photos

1. **Prepare photos**: Choose 4-6 of your best photography works
   - Recommended size: 600-800px wide
   - Aspect ratio: 16:9 or 4:3
   - File size: < 500KB each
   
2. **Place photos** in this directory:
   ```
   public/images/
     ├── photo1.jpg
     ├── photo2.jpg
     ├── photo3.jpg
     └── photo4.jpg
   ```

3. **Update** `src/components/Main.vue`:
   ```javascript
   photos: [
     { id: 1, src: '/images/photo1.jpg', title: 'Your Title' },
     { id: 2, src: '/images/photo2.jpg', title: 'Your Title' },
     { id: 3, src: '/images/photo3.jpg', title: 'Your Title' },
     { id: 4, src: '/images/photo4.jpg', title: 'Your Title' },
   ]
   ```

### 💡 Tips:

- Choose photos with harmonious colors
- Prefer horizontal composition (16:9 or 4:3)
- Avoid pure white/black backgrounds for better frosted glass effect
