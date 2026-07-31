<template>
  <div class="experiments-section">
    <h2>Experiments</h2>
    <div class="experiment-grid">
      <article class="experiment-card" v-for="item in experiments" :key="item.title">
        <div class="experiment-meta">
          <span class="tag">{{ item.tag }}</span>
          <span class="year">{{ item.year }}</span>
        </div>
        <h3>{{ item.title }}</h3>
        <p class="summary">{{ item.summary }}</p>
        <ul>
          <li v-for="point in item.points" :key="point">{{ point }}</li>
        </ul>
      </article>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Experiments',
  data() {
    return {
      experiments: [
        {
          title: 'Seedream unified understanding and generation',
          tag: 'Multimodal foundation model',
          year: '2026',
          summary: 'Exploring unified visual understanding and generation at ByteDance Seed through representation, architecture, scaling, and evaluation experiments.',
          points: [
            'VAE/ViT visual representations and Transfusion/OmniGen-style training',
            'MoE/MoT scaling, continued training, and high-resolution analysis',
            'Companion inference, weekly evaluation, observability, and reproducibility tooling'
          ]
        },
        {
          title: 'Multimodal agent diagnostics',
          tag: 'Syll / EvoGUI',
          year: '2026',
          summary: 'Studying practical cross-surface agents and trajectory-level evaluation for GUI state evolution.',
          points: [
            'Syll connects chat interfaces, memory, skills, tools, and GUI execution',
            'EvoGUI converts logged trajectories into temporal, causal, and reachability probes',
            'Evaluates multimodal agents beyond single-screen perception and end-to-end success'
          ]
        },
        {
          title: 'Scalable diffusion transformers',
          tag: 'DiffMoE',
          year: '2025',
          summary: 'Testing sparse scaling strategies for diffusion transformers under fixed activated parameter budgets.',
          points: [
            'Dynamic token selection and batch-level global token pool',
            'Noise- and sample-aware capacity prediction during inference',
            'ImageNet and text-to-image evaluations for parameter-efficient scaling'
          ]
        },
        {
          title: 'Flow-model acceleration',
          tag: 'FlowTurbo',
          year: '2024-2026',
          summary: 'Accelerating flow-based image generation while preserving or improving generation quality.',
          points: [
            'Velocity refiner for real-time flow-based generation',
            'Multi-stage refinement for stronger class-conditional and text-to-image results',
            'Published at NeurIPS 2024 and extended in TPAMI 2026'
          ]
        }
      ]
    }
  }
}
</script>

<style scoped>
.experiments-section {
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

.experiment-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: var(--spacing-lg);
}

.experiment-card {
  background: var(--bg-card);
  border: 1px solid var(--border-medium);
  border-radius: var(--radius-md);
  padding: 22px;
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
}

.experiment-card:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-lg);
  border-color: var(--border-active);
}

.experiment-meta {
  display: flex;
  justify-content: space-between;
  gap: var(--spacing-sm);
  align-items: center;
  margin-bottom: var(--spacing-sm);
}

.tag,
.year {
  font-size: var(--text-xs);
  font-weight: 600;
  color: var(--primary-color);
}

.tag {
  padding: 5px 10px;
  background: var(--bg-hover);
  border: 1px solid var(--border-light);
  border-radius: var(--radius-sm);
}

h3 {
  color: var(--text-primary);
  font-size: var(--h3-size);
  line-height: 1.35;
  margin: 0 0 var(--spacing-sm);
}

.summary {
  color: var(--text-body);
  font-size: var(--text-base);
  line-height: 1.7;
  margin-bottom: var(--spacing-sm);
}

ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

li {
  color: var(--text-secondary);
  font-size: var(--text-sm);
  line-height: 1.7;
  padding-left: 18px;
  position: relative;
  margin-bottom: 6px;
}

li::before {
  content: '';
  position: absolute;
  left: 0;
  top: 0.75em;
  width: 6px;
  height: 6px;
  background: var(--primary-color);
  border-radius: 50%;
}

li:last-child {
  margin-bottom: 0;
}

@media (max-width: 900px) {
  .experiment-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .experiment-card {
    padding: var(--spacing-md);
  }

  .experiment-meta {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
