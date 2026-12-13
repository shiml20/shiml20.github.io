<template>
  <div class="awards-section">
    <h2>Honors and Awards</h2>
    
    <div class="card">
      <h3>Scholarships</h3>
      <div class="award-item" v-for="(award, index) in scholarships" :key="index">
        <span class="award-title" v-html="award.title"></span>
        <span class="award-date">{{ award.date }}</span>
      </div>
    </div>

    <div class="card">
      <h3>Other Honors and Awards</h3>
      <div class="award-item" v-for="(award, index) in otherAwards" :key="index">
        <span class="award-title">{{ award.title }}</span>
        <span class="award-date">{{ award.date }}</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { scholarships, otherAwards } from '../../content/awards.js'
</script>

<style scoped>
.awards-section {
  margin-bottom: 0.5rem;
}

.card {
  background: transparent;
  border: none;
  box-shadow: none;
  border-radius: 0;
  padding: 0;
  margin: 0 0 1.8rem;
}

.card:last-child {
  margin-bottom: 0;
}

h3 {
  margin: 0 0 0.85rem;
  color: var(--text-primary);
  font-family: var(--font-serif);
  font-size: 1.15rem;
  font-weight: 650;
  padding-bottom: 0.45rem;
  border-bottom: 1px solid var(--border-medium);
}

.award-item {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 1rem;
  margin: 0;
  padding: 0.7rem 0;
  border-bottom: 1px solid var(--border-light);
  font-size: var(--text-base);
}

.award-item:last-child {
  border-bottom: none;
}

.award-title {
  flex: 1;
  font-weight: 500;
  color: var(--text-body);
  min-width: 0;
}

.award-title :deep(strong) {
  color: var(--primary-color);
  font-weight: 600;
}

.award-date {
  flex-shrink: 0;
  color: var(--text-secondary);
  font-style: italic;
  font-weight: 550;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}

@media (max-width: 768px) {
  .award-item {
    flex-direction: column;
    gap: 0.2rem;
    align-items: flex-start;
  }
}
</style>
