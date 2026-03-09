<script>
export default {
  name: 'Photography',
  data() {
    return {
      // 便利贴分类，每个分类可以包含多张图片
      categories: [
        { 
          id: 1, 
          title: 'Nature',
          description: '',
          color: 'green',
          images: [
            { id: 1, src: './images/photography/nature/photo_01.jpg', caption: '' },
            { id: 2, src: './images/photography/nature/photo_02.jpg', caption: '' },
            { id: 3, src: './images/photography/nature/photo_03.jpg', caption: '' },
            { id: 4, src: './images/photography/nature/photo_05.jpg', caption: '' },
            { id: 5, src: './images/photography/nature/photo_06.jpg', caption: '' },
            { id: 6, src: './images/photography/nature/photo_07.jpg', caption: '' },
            { id: 7, src: './images/photography/nature/photo_08.jpg', caption: '' },
            { id: 8, src: './images/photography/nature/photo_09.jpg', caption: '' },
          ]
        },
        { 
          id: 2, 
          title: 'Ocean',
          description: '',
          color: 'blue',
          images: [
            { id: 9, src: './images/photography/ocean/photo_26.jpg', caption: '' },
            { id: 10, src: './images/photography/ocean/photo_27.jpg', caption: '' },
            { id: 11, src: './images/photography/ocean/photo_28.jpg', caption: '' },
            { id: 12, src: './images/photography/ocean/photo_29.jpg', caption: '' },
            { id: 13, src: './images/photography/ocean/260221-qingdao-日出-1-compressed.jpg', caption: '' },
            { id: 14, src: './images/photography/ocean/260221-qingdao-日出-2-compressed.jpg', caption: '' },
          ]
        },
        { 
          id: 3, 
          title: 'City',
          description: '',
          color: 'purple',
          images: [
            { id: 15, src: './images/photography/buildings/photo_14.jpg', caption: '' },
            { id: 16, src: './images/photography/buildings/photo_16.jpg', caption: '' },
            { id: 17, src: './images/photography/buildings/photo_19.jpg', caption: '' },
          ]
        },
        { 
          id: 4, 
          title: 'Animals',
          description: '',
          color: 'orange',
          images: [
            { id: 18, src: './images/photography/animals/photo_31.jpg', caption: '' },
            { id: 19, src: './images/photography/animals/photo_32.jpg', caption: '' },
            { id: 20, src: './images/photography/animals/photo_33.jpg', caption: '' },
            { id: 21, src: './images/photography/animals/photo_35.jpg', caption: '' },
          ]
        },
      ],
      selectedCategory: null,  // 当前选中的分类
      currentImageIndex: 0,    // 当前显示的图片索引
    }
  },
  computed: {
    selectedImages() {
      if (!this.selectedCategory) return []
      const category = this.categories.find(c => c.id === this.selectedCategory)
      return category ? category.images : []
    },
    currentImage() {
      return this.selectedImages[this.currentImageIndex] || null
    },
    hasMultipleImages() {
      return this.selectedImages.length > 1
    }
  },
  methods: {
    selectCategory(categoryId) {
      if (this.selectedCategory === categoryId) {
        this.selectedCategory = null
      } else {
        this.selectedCategory = categoryId
        this.currentImageIndex = 0  // 重置到第一张图片
      }
    },
    nextImage() {
      if (this.currentImageIndex < this.selectedImages.length - 1) {
        this.currentImageIndex++
      }
    },
    prevImage() {
      if (this.currentImageIndex > 0) {
        this.currentImageIndex--
      }
    },
    handleKeydown(e) {
      if (!this.selectedCategory) return
      if (e.key === 'ArrowRight') this.nextImage()
      if (e.key === 'ArrowLeft') this.prevImage()
    }
  },
  mounted() {
    window.addEventListener('keydown', this.handleKeydown)
  },
  beforeUnmount() {
    window.removeEventListener('keydown', this.handleKeydown)
  }
}
</script>

<template>
  <section id="photography" class="photo-section">
    <h2>Photography</h2>
    
    <!-- 便利贴标签，支持多行排列 -->
    <div class="sticky-notes">
      <div 
        v-for="category in categories" 
        :key="category.id"
        class="sticky-note"
        :class="[
          'sticky-note',
          `color-${category.color}`,
          { 'active': selectedCategory === category.id }
        ]"
        @click="selectCategory(category.id)"
      >
        <div class="note-badge">
          <span class="badge-text">{{ category.images.length }} photos</span>
        </div>
        <div class="note-content">
          <div class="note-title">{{ category.title }}</div>
          <div class="note-description">{{ category.description }}</div>
        </div>
      </div>
    </div>

    <!-- 展开的图片显示区域 -->
    <transition name="fade">
      <div v-if="selectedCategory && currentImage" class="photo-viewer">
        <div class="photo-frame">
          <!-- 图片导航按钮 -->
          <button 
            v-if="hasMultipleImages && currentImageIndex > 0"
            class="nav-btn prev-btn"
            @click="prevImage"
          >
            ←
          </button>
          
          <img
            :src="currentImage.src"
            :alt="currentImage.caption"
            loading="lazy"
          />
          
          <button 
            v-if="hasMultipleImages && currentImageIndex < selectedImages.length - 1"
            class="nav-btn next-btn"
            @click="nextImage"
          >
            →
          </button>
          
          <div class="photo-caption">
            <div class="caption-header">
              <h3>{{ currentImage.caption }}</h3>
              <span class="image-counter" v-if="hasMultipleImages">
                {{ currentImageIndex + 1 }} / {{ selectedImages.length }}
              </span>
            </div>
            <p>{{ categories.find(c => c.id === selectedCategory).description }}</p>
          </div>
        </div>
        
        <!-- 缩略图导航（如果有多张图片） -->
        <div v-if="hasMultipleImages" class="thumbnails">
          <div 
            v-for="(image, index) in selectedImages" 
            :key="image.id"
            class="thumbnail"
            :class="{ 'active': index === currentImageIndex }"
            @click="currentImageIndex = index"
          >
            <img :src="image.src" :alt="image.caption" loading="lazy" />
          </div>
        </div>
      </div>
    </transition>
  </section>
</template>

<style scoped>
.photo-section {
  background: var(--bg-primary);
  border-radius: var(--radius-lg);
  padding: var(--spacing-xl);
  margin-top: var(--spacing-xl);
  box-shadow: var(--shadow-sm);
}

.photo-section h2 {
  font-size: 1.8em;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: var(--spacing-xl);
  font-family: 'Georgia', serif;
}

/* 便利贴容器 - 支持多行 */
.sticky-notes {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
  gap: var(--spacing-lg);
  max-width: 1200px;
  margin: 0 auto var(--spacing-xl);
  justify-items: center;
}

/* 单个便利贴 */
.sticky-note {
  width: 160px;
  height: 150px;
  padding: 0;
  border-radius: 6px;
  box-shadow: 
    0 2px 8px rgba(0, 0, 0, 0.1),
    0 1px 3px rgba(0, 0, 0, 0.06);
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  transform: rotate(-2deg);
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.sticky-note:nth-child(even) {
  transform: rotate(2deg);
}

.sticky-note:nth-child(3n) {
  transform: rotate(-1.5deg);
}

.sticky-note:nth-child(5n) {
  transform: rotate(1.5deg);
}

/* 便利贴颜色主题 */
.sticky-note.color-yellow {
  background: linear-gradient(135deg, #fef9c3 0%, #fde68a 100%);
}

.sticky-note.color-purple {
  background: linear-gradient(135deg, #ddd6fe 0%, #c4b5fd 100%);
}

.sticky-note.color-blue {
  background: linear-gradient(135deg, #bfdbfe 0%, #93c5fd 100%);
}

.sticky-note.color-orange {
  background: linear-gradient(135deg, #fed7aa 0%, #fdba74 100%);
}

.sticky-note.color-green {
  background: linear-gradient(135deg, #bbf7d0 0%, #86efac 100%);
}

.sticky-note.color-pink {
  background: linear-gradient(135deg, #fbcfe8 0%, #f9a8d4 100%);
}

.sticky-note.color-red {
  background: linear-gradient(135deg, #fecaca 0%, #fca5a5 100%);
}

.sticky-note.color-teal {
  background: linear-gradient(135deg, #99f6e4 0%, #5eead4 100%);
}

.sticky-note.color-indigo {
  background: linear-gradient(135deg, #c7d2fe 0%, #a5b4fc 100%);
}

.sticky-note.color-amber {
  background: linear-gradient(135deg, #fde68a 0%, #fcd34d 100%);
}

.sticky-note:hover {
  transform: rotate(0deg) translateY(-8px);
  box-shadow: 
    0 12px 24px rgba(167, 139, 250, 0.2),
    0 4px 8px rgba(0, 0, 0, 0.1);
}

.sticky-note.active {
  transform: rotate(0deg) translateY(-4px) scale(1.05);
  box-shadow: 
    0 0 0 3px var(--primary-color),
    0 12px 24px rgba(167, 139, 250, 0.3);
  background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-hover) 100%);
}

/* 便利贴徽章（顶部） */
.note-badge {
  background: rgba(161, 160, 151, 0.02);
  padding: 6px 12px;
  text-align: center;
  border-bottom: 1px dashed rgba(0, 0, 0, 0.1);
}

.badge-text {
  font-size: 0.7em;
  font-weight: 600;
  color: rgba(0, 0, 0, 0.5);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.sticky-note.active .badge-text {
  color: rgba(255, 255, 255, 0.9);
  background: rgba(255, 255, 255, 0.1);
  padding: 2px 8px;
  border-radius: 10px;
}

/* 便利贴内容区域 */
.note-content {
  padding: var(--spacing-md);
  display: flex;
  flex-direction: column;
  flex: 1;
  justify-content: center;
}

/* 便利贴标题 */
.note-title {
  font-size: 1.1em;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: var(--spacing-xs);
  line-height: 1.3;
  font-family: 'Georgia', serif;
  text-align: center;
}

.sticky-note.active .note-title {
  color: white;
}

/* 便利贴描述 */
.note-description {
  font-size: 0.85em;
  color: var(--text-secondary);
  line-height: 1.4;
  text-align: center;
}

.sticky-note.active .note-description {
  color: rgba(255, 255, 255, 0.9);
}

/* 图片展示区域 */
.photo-viewer {
  margin-top: var(--spacing-xl);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--spacing-lg);
}

.photo-frame {
  max-width: 800px;
  width: 100%;
  background: var(--bg-primary);
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: 
    0 20px 40px rgba(167, 139, 250, 0.15),
    0 0 0 1px rgba(167, 139, 250, 0.1);
  position: relative;
}

.photo-frame img {
  width: 100%;
  height: auto;
  display: block;
  object-fit: cover;
}

/* 图片导航按钮 */
.nav-btn {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.9);
  border: none;
  font-size: 1.5em;
  color: var(--primary-color);
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  z-index: 10;
}

.nav-btn:hover {
  background: var(--primary-color);
  color: white;
  transform: translateY(-50%) scale(1.1);
}

.prev-btn {
  left: 16px;
}

.next-btn {
  right: 16px;
}

.photo-caption {
  padding: var(--spacing-lg);
  background: linear-gradient(to bottom, rgba(167, 139, 250, 0.05), transparent);
}

.caption-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--spacing-xs);
}

.photo-caption h3 {
  font-size: 1.3em;
  font-weight: 600;
  color: var(--text-primary);
  font-family: 'Georgia', serif;
}

.image-counter {
  font-size: 0.9em;
  color: var(--text-secondary);
  background: rgba(167, 139, 250, 0.1);
  padding: 4px 12px;
  border-radius: 12px;
  font-weight: 500;
}

.photo-caption p {
  font-size: 0.95em;
  color: var(--text-secondary);
  line-height: 1.6;
}

/* 缩略图导航 */
.thumbnails {
  display: flex;
  gap: var(--spacing-sm);
  flex-wrap: wrap;
  justify-content: center;
  max-width: 800px;
}

.thumbnail {
  width: 80px;
  height: 60px;
  border-radius: var(--radius-sm);
  overflow: hidden;
  cursor: pointer;
  border: 3px solid transparent;
  transition: all 0.3s ease;
  opacity: 0.6;
}

.thumbnail:hover {
  opacity: 1;
  transform: scale(1.05);
}

.thumbnail.active {
  border-color: var(--primary-color);
  opacity: 1;
  box-shadow: 0 4px 12px rgba(167, 139, 250, 0.3);
}

.thumbnail img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* 淡入淡出动画 */
.fade-enter-active, .fade-leave-active {
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

.fade-enter-from {
  opacity: 0;
  transform: translateY(20px);
}

.fade-leave-to {
  opacity: 0;
  transform: translateY(-20px);
}

/* 响应式设计 */
@media (max-width: 992px) {
  .photo-section {
    padding: var(--spacing-lg);
  }

  .sticky-notes {
    grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
    gap: var(--spacing-md);
  }

  .sticky-note {
    width: 140px;
    height: 130px;
  }
}

@media (max-width: 768px) {
  .photo-section {
    padding: var(--spacing-md);
  }

  .sticky-notes {
    grid-template-columns: repeat(auto-fill, minmax(130px, 1fr));
    gap: var(--spacing-sm);
  }

  .sticky-note {
    width: 130px;
    height: 120px;
  }
  
  .note-content {
    padding: var(--spacing-sm);
  }

  .note-title {
    font-size: 0.95em;
  }

  .note-description {
    font-size: 0.8em;
  }
  
  .badge-text {
    font-size: 0.65em;
  }

  .nav-btn {
    width: 40px;
    height: 40px;
    font-size: 1.2em;
  }

  .prev-btn {
    left: 8px;
  }

  .next-btn {
    right: 8px;
  }

  .photo-caption h3 {
    font-size: 1.1em;
  }

  .photo-caption p {
    font-size: 0.9em;
  }
  
  .thumbnail {
    width: 60px;
    height: 45px;
  }
}

@media (max-width: 480px) {
  .sticky-notes {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .sticky-note {
    width: 100%;
    max-width: 150px;
  }
}
</style>
