<script>
import { categories } from '../../content/photography.js'

export default {
  name: 'Photography',
  data() {
    return {
      // 便利贴分类，每个分类可以包含多张图片
      categories,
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
      if (e.key === 'ArrowRight') { e.preventDefault(); this.nextImage() }
      if (e.key === 'ArrowLeft') { e.preventDefault(); this.prevImage() }
      if (e.key === 'Escape') this.selectedCategory = null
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
            type="button"
            class="nav-btn prev-btn"
            aria-label="Previous photo"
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
            type="button"
            class="nav-btn next-btn"
            aria-label="Next photo"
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
  background: transparent;
  border-radius: 0;
  padding: 0;
  margin-top: 0;
  box-shadow: none;
}

.photo-section h2 {
  font-size: var(--h2-size);
  font-weight: 650;
  color: var(--text-primary);
  margin-bottom: var(--spacing-xl);
  font-family: var(--font-serif);
  position: relative;
  padding-bottom: var(--spacing-xs);
}

.photo-section h2::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 40px;
  height: 2px;
  background: var(--primary-color);
}

.sticky-notes {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(148px, 1fr));
  gap: var(--spacing-md);
  max-width: 100%;
  margin: 0 auto 1.6rem;
  justify-items: center;
}

.sticky-note {
  width: 148px;
  height: 132px;
  padding: 0;
  border-radius: var(--radius-md);
  border: 1px solid var(--border-medium);
  box-shadow: none;
  cursor: pointer;
  transition: border-color 160ms var(--ease-out), background 160ms var(--ease-out), transform 160ms var(--ease-out);
  position: relative;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  background: var(--bg-surface);
}

.sticky-note.color-yellow,
.sticky-note.color-purple,
.sticky-note.color-blue,
.sticky-note.color-orange,
.sticky-note.color-green,
.sticky-note.color-pink,
.sticky-note.color-red,
.sticky-note.color-teal,
.sticky-note.color-indigo,
.sticky-note.color-amber {
  background: var(--bg-surface);
}

.sticky-note:hover {
  border-color: var(--primary-color);
  transform: translateY(-2px);
}

.sticky-note.active {
  transform: none;
  border-color: var(--primary-color);
  background: var(--primary-color);
  box-shadow: none;
}

.note-badge {
  padding: 6px 10px;
  text-align: center;
  border-bottom: 1px solid var(--border-light);
}

.badge-text {
  font-size: 0.7em;
  font-weight: 600;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.sticky-note.active .badge-text {
  color: rgba(250, 250, 252, 0.9);
}

.note-content {
  padding: var(--spacing-sm);
  display: flex;
  flex-direction: column;
  flex: 1;
  justify-content: center;
}

.note-title {
  font-size: 1.05em;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 4px;
  line-height: 1.3;
  font-family: var(--font-serif);
  text-align: center;
}

.sticky-note.active .note-title {
  color: #fafafc;
}

.note-description {
  font-size: 0.85em;
  color: var(--text-secondary);
  line-height: 1.4;
  text-align: center;
}

.sticky-note.active .note-description {
  color: rgba(250, 250, 252, 0.88);
}

.photo-viewer {
  margin-top: 0.5rem;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--spacing-md);
}

.photo-frame {
  max-width: 800px;
  width: 100%;
  background: var(--bg-primary);
  border-radius: var(--radius-md);
  overflow: hidden;
  border: 1px solid var(--border-medium);
  box-shadow: none;
  position: relative;
}

.photo-frame img {
  width: 100%;
  height: auto;
  display: block;
  object-fit: cover;
}

.nav-btn {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: rgba(250, 250, 252, 0.94);
  border: 1px solid var(--border-medium);
  font-size: 1.2em;
  color: var(--primary-color);
  cursor: pointer;
  transition: background 160ms var(--ease-out), color 160ms var(--ease-out);
  z-index: 10;
}

.nav-btn:hover {
  background: var(--bg-surface);
  color: var(--primary-hover);
}

.prev-btn { left: 12px; }
.next-btn { right: 12px; }

.photo-caption {
  padding: 0.9rem 1rem 1.1rem;
  border-top: 1px solid var(--border-light);
}

.caption-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 0.75rem;
  flex-wrap: wrap;
}

.photo-caption h3 {
  margin: 0;
  font-family: var(--font-serif);
  font-size: 1.05rem;
  color: var(--text-primary);
}

.image-counter {
  color: var(--text-secondary);
  font-size: var(--text-sm);
  font-variant-numeric: tabular-nums;
}

.photo-caption p {
  margin: 0.35rem 0 0;
  color: var(--text-secondary);
  font-size: var(--text-base);
}

.thumbnails {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  justify-content: center;
  max-width: 800px;
}

.thumbnail {
  width: 72px;
  height: 54px;
  border-radius: var(--radius-sm);
  overflow: hidden;
  border: 1px solid var(--border-medium);
  cursor: pointer;
  opacity: 0.72;
  transition: opacity 160ms var(--ease-out), border-color 160ms var(--ease-out);
}

.thumbnail img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.thumbnail:hover,
.thumbnail.active {
  opacity: 1;
  border-color: var(--primary-color);
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 180ms var(--ease-out);
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

@media (max-width: 768px) {
  .sticky-notes {
    grid-template-columns: repeat(auto-fill, minmax(130px, 1fr));
  }

  .sticky-note {
    width: 130px;
    height: 118px;
  }

  .nav-btn {
    width: 36px;
    height: 36px;
  }

  .prev-btn { left: 8px; }
  .next-btn { right: 8px; }

  .thumbnail {
    width: 60px;
    height: 45px;
  }
}

@media (max-width: 480px) {
  .sticky-notes {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .sticky-note {
    width: 100%;
    max-width: none;
  }
}
</style>
