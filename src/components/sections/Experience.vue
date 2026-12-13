<template>
  <div class="experience-section">
    <h2>Experience</h2>
    <div class="card">
      <div v-for="item in experiences" :key="item.company" class="experience-item">
        <div class="experience-header">
          <div class="company-info">
            <h3 class="company-name">{{ item.company }}</h3>
            <p class="position">{{ item.position }}</p>
          </div>
          <div class="date-location">
            <span class="date">{{ item.date }}</span>
            <span class="location">{{ item.location }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { experiences } from '../../content/experience.js'
</script>

<style scoped>
.experience-section {
  margin-bottom: 0.5rem;
}

.card {
  background: transparent;
  border: none;
  box-shadow: none;
  padding: 0;
  border-radius: 0;
}

.experience-item {
  margin: 0;
  padding: 1.15rem 0;
  border-bottom: 1px solid var(--border-medium);
}

.experience-item:first-child {
  padding-top: 0.15rem;
}

.experience-item:last-child {
  border-bottom: none;
  padding-bottom: 0;
}

.experience-header {
  display: flex;
  justify-content: space-between;
  gap: 1.25rem;
  align-items: baseline;
}

.company-name {
  font-family: var(--font-serif);
  color: var(--text-primary);
  font-size: 1.15rem;
  font-weight: 650;
  margin: 0 0 0.25rem;
}

.position {
  color: var(--text-body);
  margin: 0;
  font-size: var(--text-base);
}

.date-location {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.15rem;
  color: var(--text-secondary);
  font-size: var(--text-sm);
  flex-shrink: 0;
  text-align: right;
}

.date {
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
  font-weight: 550;
}

@media (max-width: 768px) {
  .experience-header {
    flex-direction: column;
    gap: 0.45rem;
  }

  .date-location {
    align-items: flex-start;
    flex-direction: row;
    flex-wrap: wrap;
    gap: 0.45rem;
    text-align: left;
  }
}
</style>
