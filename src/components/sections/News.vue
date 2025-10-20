<template>
  <div class="news-section">
    <h2>News</h2>
    <div class="card">
      <div class="news-item" v-for="(item, index) in newsItems" :key="index">
        <span class="news-date">{{ item.date }}</span>
        <span class="news-content" v-html="item.content"></span>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'News',
  data() {
    return {
      newsItems: [
        {
          date: '2025-10',
          // content: '🔥 SVG is released. I worked with [Haolin Wang](https://howlin-wang.github.io/).'
          // content: '🔥 SVG is released. I worked with <a href="https://howlin-wang.github.io/" target="_blank" rel="noopener noreferrer">Haolin Wang</a>.'
          content: '🔥 SVG is released. I worked with <a href="https://howlin-wang.github.io/" target="_blank" rel="noopener noreferrer">Haolin Wang</a> to make it happen.'
        },
        {
          date: '2025-10',
          content: '🔥 AdaptiveNN is accepted to Nature Machine Intelligence 2025.'
        },
        {
          date: '2025-06',
          content: '🎓 Graduated from Tsinghua University with a bachelor\'s degree.'
        },
        {
          date: '2025-03',
          content: '🚀 DiffMoE is released. A nice academic journey with co-authors.'
        },
        {
          date: '2024-09',
          content: '⚡️ FlowTurbo is accepted to NeurIPS 2024. A nice academic journey with Wenliang Zhao.'
        },
        {
          date: '2024-06',
          content: '🔮 One Paper is accepted to Particuology. A memorable start with Zirui Xia and Quan Zou.'
        }
      ]
    }
  }
}
</script>

<style scoped>
.news-section {
  margin-bottom: 40px;
}

h2 {
  color: var(--text-primary);
  font-size: var(--h2-size);
  margin-bottom: var(--spacing-lg);
  font-weight: 700;
  position: relative;
  padding-bottom: var(--spacing-xs);
}

h2::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 50px;
  height: 3px;
  background: var(--primary-color);
  border-radius: 2px;
}

.card {
  background: var(--bg-card);
  border-radius: var(--radius-lg);
  padding: 22px;
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
  border: 1px solid var(--border-medium);
}

.card:hover {
  box-shadow: var(--shadow-lg);
  transform: translateY(-3px);
  border-color: var(--border-active);
}

.news-item {
  display: flex;
  margin: var(--spacing-xs) 0;
  padding: var(--spacing-xs);
  border-radius: var(--radius-sm);
  transition: all 0.3s ease;
  font-size: var(--text-base);
}

.news-item:hover {
  background: var(--bg-hover);
  transform: translateX(5px);
}

.news-date {
  flex-shrink: 0;
  font-weight: 700;
  color: var(--primary-color);
  margin-right: var(--spacing-sm);
  min-width: 75px;
  font-size: var(--text-base);
}

.news-content {
  flex: 1;
  color: var(--text-body);
  line-height: 1.6;
  font-size: var(--text-base);
}

/* 链接样式 */
.news-content :deep(a) {
  color: var(--primary-color);
  text-decoration: none;
  font-weight: 500;
  border-bottom: 1px solid transparent;
  transition: all 0.2s ease;
}

.news-content :deep(a:hover) {
  color: var(--primary-hover);
  border-bottom-color: var(--primary-hover);
}


@media (max-width: 768px) {
  .card {
    padding: var(--spacing-md);
  }
  
  .news-item {
    flex-direction: column;
    gap: 4px;
  }
  
  .news-date {
    min-width: auto;
    font-size: var(--text-sm);
    margin-bottom: 2px;
  }
  
  .news-content {
    font-size: var(--text-sm);
  }
}




@media (max-width: 480px) {
  .card {
    padding: var(--spacing-sm);
  }
  
  .news-date,
  .news-content {
    font-size: var(--text-xs);
  }
}
</style>
