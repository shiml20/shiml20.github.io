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

<script setup>
import { newsItems } from '../../content/news.js'
</script>

<style scoped>
.news-section {
  margin-bottom: 0.5rem;
}

.card {
  background: transparent;
  border-radius: 0;
  padding: 0;
  border: none;
  box-shadow: none;
}

.timeline {
  position: relative;
  padding-left: 28px;
}

.timeline::before {
  content: '';
  position: absolute;
  left: 4px;
  top: 0.55rem;
  bottom: 0.55rem;
  width: 1px;
  background: var(--border-medium);
}

.news-item {
  position: relative;
  margin: 0 0 1rem;
  font-size: var(--text-base);
}

.news-item:last-child {
  margin-bottom: 0;
}

.timeline-marker {
  position: absolute;
  left: -24px;
  top: 0.7rem;
  width: 7px;
  height: 7px;
  background: var(--primary-color);
  border-radius: 50%;
}

.news-content-wrapper {
  display: flex;
  gap: 0.85rem;
  align-items: baseline;
  padding: 0.15rem 0;
}

.news-date {
  flex-shrink: 0;
  font-weight: 600;
  color: var(--primary-color);
  min-width: 4.5rem;
  font-size: 0.9em;
  font-variant-numeric: tabular-nums;
}

.news-content {
  flex: 1;
  color: var(--text-body);
  line-height: 1.7;
}

.news-content :deep(a) {
  color: var(--primary-color);
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 0.18em;
}

.news-content :deep(a:hover) {
  color: var(--primary-hover);
}

@media (max-width: 768px) {
  .news-content-wrapper {
    flex-direction: column;
    gap: 0.2rem;
  }

  .news-date {
    min-width: auto;
  }
}
</style>
