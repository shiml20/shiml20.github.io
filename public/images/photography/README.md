# Photography Gallery Directory

## 📸 Photography Categories

### 1. Nature - Green
Includes natural landscapes such as mountains, grasslands, lakes, and forests.

### 2. Ocean - Blue
Includes ocean-themed photos such as seaside, beaches, and waves.

### 3. City - Purple
Includes urban scenes such as city night views, skyscrapers, and modern architecture.

### 4. Animals - Orange
Includes wildlife photos such as giraffes, flamingos, lions, and zebras.

### 5. Processed - Amber
Includes creative post-processing works such as black & white art, long exposure, and double exposure.

## 📂 Directory Structure

```
photography/
├── nature/          # Natural Scenery
│   ├── photo_01.jpg ~ photo_13.jpg
├── ocean/           # Ocean Views
│   ├── photo_26.jpg ~ photo_29.jpg
├── buildings/       # Urban Architecture
│   ├── photo_14.jpg, photo_16.jpg, photo_19.jpg
├── animals/         # Wildlife
│   ├── photo_31.jpg ~ photo_35.jpg
└── processed/       # Creative Post-Processing
    ├── photo_15.jpg, photo_18.jpg, photo_20.jpg ~ photo_24.jpg, photo_30.jpg, photo_36.jpg
```

## 🎨 Color Themes

| Category | Color | Gradient |
|----------|-------|----------|
| Nature | Green | #bbf7d0 → #86efac |
| Ocean | Blue | #bfdbfe → #93c5fd |
| City | Purple | #ddd6fe → #c4b5fd |
| Animals | Orange | #fed7aa → #fdba74 |
| Processed | Amber | #fde68a → #fcd34d |

## 💡 Adding New Photos

1. Place new photos in the corresponding category folder
2. Add to the `categories` array in `src/components/sections/Photography.vue`
3. Ensure unique image IDs
4. Add appropriate captions
