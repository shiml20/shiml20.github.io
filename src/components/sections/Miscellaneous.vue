<template>
  <div class="misc-section">
    <h2>Miscellaneous</h2>
    <div class="card">
      <p>
        <strong>Conference Reviewer:</strong> ICLR, CVPR, ECCV<br>
        <strong>Undergraduate Teaching:</strong> Undergraduate class counselor (Undergraduate Students of the Class of 2025, Department of Automation, Tsinghua University). Hope they have a good undergraduate study life in Tsinghua.<br>
        <strong>Interests:</strong> Photography, Basketball, Rubik's Cube, Ping-pong. My favorite activities include capturing moments through photography, 
        playing basketball with friends and watching NBA, my favorite NBA player is Stephen Curry.<br>
        <strong>Gaming:</strong> Texas Hold’em poker, Honor of Kings, DNF. I enjoy the uncertainty in life, so I like the games that involve strategy and luck.<br>
        <strong>Sports:</strong> Regular participant in Tsinghua sports competitions including "Last Kick", "Purple Summit", and "Ma Yuehan Cup"<br>
        <strong>Volunteering and Social Practice:</strong> I'm a leader and deep participant in various volunteering and social practice activities. 
        I've led team to Japan, UK, and multiple provinces in China for social practice programs,
        especially focusing on rural revitalization, education and community service. 
        I established the "Tsing-Young Project" focusing on rural education and the "A-Star Exploration Project" focusing on undergraduate development in Department of Automation.
        
        See <a href="https://github.com/shiml20/Social-Practice">Details</a>.
      </p>
    </div>
  </div>
</template>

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
