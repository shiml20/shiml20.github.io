<template src="../../content/miscellaneous.html"></template>

<script>
export default {
  name: 'Miscellaneous'
}
</script>

<style scoped>
.misc-section {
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

.card p {
  color: var(--text-body);
  line-height: 1.7;
  margin: var(--spacing-xs) 0;
  font-size: var(--text-md);
}

.card p strong {
  color: var(--primary-color);
  font-weight: 600;
}

@media (max-width: 768px) {
  .card {
    padding: var(--spacing-md);
  }
  
  .card p {
    font-size: var(--text-base);
  }
}

@media (max-width: 480px) {
  .card {
    padding: var(--spacing-sm);
  }
  
  .card p {
    font-size: var(--text-sm);
  }
}
</style>
