<template>
  <div class="experience-section">
    <h2>Experience</h2>
    <div class="card">
      <div class="experience-item">
        <div class="experience-header">
          <div class="company-info">
            <h3 class="company-name">Seedream Team, ByteDance Seed</h3>
            <p class="position">Unified Understanding and Generation Research Intern</p>
          </div>
          <div class="date-location">
            <span class="date">2026.01 - Present</span>
            <span class="location">Beijing</span>
          </div>
        </div>
      </div>

      <div class="experience-item">
        <div class="experience-header">
          <div class="company-info">
            <h3 class="company-name">Kling Team, Kuaishou Technology</h3>
            <p class="position">Video Generation Intern</p>
          </div>
          <div class="date-location">
            <span class="date">2024.07 - 2025.12</span>
            <span class="location">Beijing</span>
          </div>
        </div>
      </div>

      <div class="experience-item">
        <div class="experience-header">
          <div class="company-info">
            <h3 class="company-name">Seedance Team, ByteDance</h3>
            <p class="position">Video Generation Intern</p>
          </div>
          <div class="date-location">
            <span class="date">2024.06 - 2024.07</span>
            <span class="location">Beijing</span>
          </div>
        </div>
      </div>

      <div class="experience-item">
        <div class="experience-header">
          <div class="company-info">
            <h3 class="company-name">Zhuoshi Fund</h3>
            <p class="position">Quantitative Researcher</p>
          </div>
          <div class="date-location">
            <span class="date">2023.08 - 2023.11</span>
            <span class="location">Beijing</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Experience'
}
</script>

<style scoped>
.experience-section {
  padding: 0 0 24px 0;
}

h2 {
  color: var(--text-primary);
  font-size: var(--h2-size);
  margin-bottom: var(--spacing-xl);
  font-weight: 700;
  position: relative;
  padding-bottom: var(--spacing-sm);
}

h2::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 60px;
  height: 3px;
  background: var(--primary-color);
  border-radius: 2px;
}

.card {
  background: var(--bg-card);
  border-radius: var(--radius-lg);
  padding: 28px 28px 10px;
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
  border: 1px solid var(--border-light);
}

.card:hover {
  box-shadow: var(--shadow-md);
  transform: translateY(-2px);
  border-color: var(--border-medium);
}

.experience-item {
  margin-bottom: 32px;
  /* padding-bottom: 32px; */
  border-bottom: 1px solid var(--border-light);
  transition: all 0.3s ease;
}

.experience-item:last-child {
  margin-bottom: 0;
  padding-bottom: 0;
  border-bottom: none;
}

.experience-item:hover {
  padding-left: var(--spacing-sm);
  border-left: 3px solid var(--primary-color);
}

.experience-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 16px;
  gap: 20px;
}

.company-info {
  flex: 1;
}

.company-name {
  color: var(--text-primary);
  font-size: var(--h3-size);
  font-weight: 600;
  margin: 0 0 6px 0;
  transition: color 0.3s ease;
}

.experience-item:hover .company-name {
  color: var(--primary-color);
}

.position {
  color: var(--text-secondary);
  font-size: var(--text-md);
  font-weight: 500;
  margin: 0;
  font-style: italic;
}

.date-location {
  flex-shrink: 0;
  text-align: right;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.date {
  color: var(--primary-color);
  font-weight: 600;
  font-size: var(--text-base);
  white-space: nowrap;
}

.location {
  color: var(--text-secondary);
  font-size: var(--text-sm);
  font-weight: 500;
}

.experience-content {
  padding-left: 0;
}

.responsibilities {
  list-style: none;
  padding: 0;
  margin: 0;
}

.responsibilities li {
  color: var(--text-body);
  font-size: var(--text-md);
  line-height: 1.8;
  margin-bottom: 10px;
  padding-left: var(--spacing-xl);
  position: relative;
  transition: all 0.3s ease;
}

.responsibilities li::before {
  content: '▹';
  position: absolute;
  left: 0;
  color: var(--primary-color);
  font-weight: bold;
  font-size: 1.2em;
}

.responsibilities li:hover {
  color: var(--text-primary);
  padding-left: 28px;
}

.responsibilities li:last-child {
  margin-bottom: 0;
}

@media (max-width: 768px) {
  .experience-header {
    flex-direction: column;
    gap: 12px;
  }

  .date-location {
    text-align: left;
    flex-direction: row;
    gap: 12px;
  }

  .date::after {
    content: '·';
    margin-left: 8px;
  }
  
  .card {
    padding: var(--spacing-lg) var(--spacing-md);
  }
  
  .company-name {
    font-size: var(--text-lg);
  }
  
  .position {
    font-size: var(--text-base);
  }
  
  .date,
  .location {
    font-size: var(--text-sm);
  }
  
  .responsibilities li {
    font-size: var(--text-base);
  }
}

@media (max-width: 480px) {
  .card {
    padding: var(--spacing-md) var(--spacing-sm);
  }
  
  .company-name {
    font-size: var(--text-md);
  }
  
  .position {
    font-size: var(--text-sm);
  }
  
  .date,
  .location {
    font-size: var(--text-xs);
  }
  
  .experience-item {
    margin-bottom: var(--spacing-lg);
  }
}
</style>
