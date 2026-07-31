<template>
  <div class="news-section">
    <h2>News</h2>
    <div class="card">
      <div class="timeline">
        <div class="news-item" v-for="(item, index) in newsItems" :key="index">
          <div class="timeline-marker"></div>
          <div class="news-content-wrapper">
            <span class="news-date">{{ item.date }}</span>
            <span class="news-content" v-html="item.content"></span>
          </div>
        </div>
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
          date: '2026-07',
          content: '🔥 EvoGUI is released: an evolution-aware benchmark for GUI state-transition understanding. Read the paper <a href="https://arxiv.org/abs/2607.17050" target="_blank" rel="noopener noreferrer">here</a>.'
        },
        {
          date: '2026-06',
          content: '🚀 Syll is released: open-source personal automation with cross-surface execution. Code is available at <a href="https://github.com/THU-SAGE/syll" target="_blank" rel="noopener noreferrer">THU-SAGE/syll</a>.'
        },
        {
          date: '2026-02',
          content: '🎉 FlowTurbo is accepted by IEEE TPAMI. Check it out <a href="https://ieeexplore.ieee.org/document/11397502" target="_blank" rel="noopener noreferrer">here</a>.'
        },
        {
          date: '2025-12',
          content: '🔥 SVG is accepted by ICLR 2026'
        },
        {
          date: '2025-12',
          // content: '🔥 SVG is released. I worked with [Haolin Wang](https://howlin-wang.github.io/).'
          // content: '🔥 SVG is released. I worked with <a href="https://howlin-wang.github.io/" target="_blank" rel="noopener noreferrer">Haolin Wang</a>.'
          content: '🔥 SVG-T2I is released. code is available at <a href="https://github.com/KlingTeam/SVG-T2I" target="_blank" rel="noopener noreferrer">SVG-T2I GitHub</a>.'
        },
        // {
        //   date: '2025-10',
        //   // content: '🔥 SVG is released. I worked with [Haolin Wang](https://howlin-wang.github.io/).'
        //   // content: '🔥 SVG is released. I worked with <a href="https://howlin-wang.github.io/" target="_blank" rel="noopener noreferrer">Haolin Wang</a>.'
        //   content: '🔥 SVG is released. I worked with <a href="https://howlin-wang.github.io/" target="_blank" rel="noopener noreferrer">Haolin Wang</a> to make it happen.'
        // },
        {
          date: '2025-10',
          content: '🔥 AdaptiveNN is accepted to Nature Machine Intelligence 2025.'
        }
        // {
          // date: '2025-06',
          // content: '🎓 Graduated from Tsinghua University with a bachelor\'s degree.'
        // },
        // {
          // date: '2025-03',
          // content: '🚀 DiffMoE is released. A nice academic journey with co-authors.'
        // },
        // {
        //   date: '2024-09',
        //   content: '⚡️ FlowTurbo is accepted to NeurIPS 2024. A nice academic journey with Wenliang Zhao.'
        // },
        // {
        //   date: '2024-06',
        //   content: '🔮 One Paper is accepted to Particuology. A memorable start with Zirui Xia and Quan Zou.'
        // }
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

.timeline {
  position: relative;
  padding-left: 40px;
}

.timeline::before {
  content: '';
  position: absolute;
  left: 12px;
  top: 12px;
  bottom: 12px;
  width: 2px;
  background: linear-gradient(to bottom, 
    var(--primary-color) 0%, 
    rgba(139, 92, 246, 0.4) 50%,
    rgba(139, 92, 246, 0.1) 100%
  );
  border-radius: 2px;
}

.news-item {
  display: flex;
  position: relative;
  margin: 0 0 var(--spacing-md) 0;
  padding: 0;
  transition: all 0.3s ease;
  font-size: var(--text-base);
}

.news-item:last-child {
  margin-bottom: 0;
}

.news-item:hover .timeline-marker {
  background: var(--primary-color);
  transform: translateY(-50%) scale(1.4);
  box-shadow: 0 0 0 6px rgba(139, 92, 246, 0.15);
}

.timeline-marker {
  position: absolute;
  left: -28px;
  top: 50%;
  transform: translateY(-50%);
  width: 8px;
  height: 8px;
  background: var(--primary-color);
  border: 3px solid var(--bg-card);
  border-radius: 50%;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  z-index: 1;
  box-shadow: 0 0 0 2px var(--primary-color);
}

.news-content-wrapper {
  display: flex;
  flex: 1;
  align-items: flex-start;
  padding: var(--spacing-sm) var(--spacing-md);
  border-radius: 10px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  background: transparent;
  border-left: 2px solid transparent;
}

.news-item:hover .news-content-wrapper {
  background: linear-gradient(to right, rgba(139, 92, 246, 0.03), transparent);
  border-left-color: var(--primary-color);
  transform: translateX(4px);
}

.news-date {
  flex-shrink: 0;
  font-weight: 600;
  color: var(--primary-color);
  margin-right: var(--spacing-md);
  min-width: 80px;
  font-size: 0.9em;
  opacity: 0.9;
}

.news-content {
  flex: 1;
  color: var(--text-body);
  line-height: 1.7;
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
  
  .timeline {
    padding-left: 30px;
  }
  
  .timeline::before {
    left: 8px;
  }
  
  .timeline-marker {
    left: -22px;
    width: 6px;
    height: 6px;
    border-width: 2px;
  }
  
  .news-content-wrapper {
    flex-direction: column;
    gap: 4px;
    padding: var(--spacing-xs) var(--spacing-sm);
  }
  
  .news-date {
    min-width: auto;
    font-size: var(--text-sm);
    margin-bottom: 2px;
    margin-right: 0;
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
