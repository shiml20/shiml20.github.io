<template>
  <div class="publications-section">
    <h2>Publications</h2>
    <p class="equal-contribution">* equal contribution</p>
    
    <div class="publication-item" v-for="(pub, index) in publications" :key="index">
      <div class="pub-image">
        <img :src="pub.image" :alt="pub.title" loading="lazy" />
      </div>
      <div class="pub-details">
        <a :href="pub.projectPage" class="pub-title" target="_blank">
          {{ pub.title }}
        </a>
        <p class="pub-authors" v-html="pub.authors"></p>
        <p class="pub-venue"><em>{{ pub.venue }}</em></p>
        <div class="pub-links">
          <a v-for="(link, linkIndex) in pub.links" :key="linkIndex" 
             :href="link.url" target="_blank" class="pub-link">
            {{ link.text }}
          </a>
        </div>
        <p class="pub-description">{{ pub.description }}</p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Publications',
  data() {
    return {
      publications: [
        {
          title: 'SVG-T2I: Scaling Up Text-to-Image Latent Diffusion Model Without Variational Autoencoder',
          authors: '<strong>Minglei Shi*</strong>, Haolin Wang*, Borui Zhang, Wenzhao Zheng, Bohan Zeng, Ziyang Yuan, Xiaoshi Wu, Yuanxing Zhang, Huan Yang, Xintao Wang, Pengfei Wan, Kun Gai, Jie Zhou, Jiwen Lu',
          venue: 'arXiv, 2025',
          image: './images/svg_t2i.png',
          projectPage: 'https://arxiv.org/abs/2512.11749',
          links: [
            { text: 'arXiv', url: 'https://arxiv.org/abs/2512.11749' },
            { text: 'code', url: 'https://github.com/KlingTeam/SVG-T2I' },
            { text: 'model zoo', url: 'https://huggingface.co/KlingTeam/SVG-T2I' }
          ],
          description: 'SVG-T2I, an experimental research project aimed at providing the community with a representation-based text-to-image generation framework for further exploration and study.'
        },
        {
          title: 'EvoGUI: An Evolution-Aware Benchmark for GUI State-Transition Understanding',
          authors: '<strong>Minglei Shi*</strong>, Yaohan Yang*, Borui Zhang, Jie Zhou, Jiwen Lu',
          venue: 'arXiv, 2026',
          image: './images/evogui_method.png',
          projectPage: 'https://arxiv.org/abs/2607.17050',
          links: [
            { text: 'arXiv', url: 'https://arxiv.org/abs/2607.17050' },
            { text: 'code', url: 'https://github.com/Yyhhh6/EvoGUI' }
          ],
          description: 'Introduced EvoGUI-Bench, an annotation-free diagnostic benchmark that converts logged GUI trajectories into temporal ordering, inverse action prediction, and reachability probes for GUI state-transition understanding.'
        },
        {
          title: 'Syll: Open-Source Personal Automation with Cross-Surface Execution',
          authors: 'Bo Zhang*, Borui Zhang*, Chenghao Jiang*, <strong>Minglei Shi*</strong>, Xiaofeng Wang, Zheng Zhu, Jie Zhou, Jiwen Lu',
          venue: 'arXiv, 2026',
          image: './images/syll_arch.png',
          projectPage: 'https://arxiv.org/abs/2606.07594',
          links: [
            { text: 'arXiv', url: 'https://arxiv.org/abs/2606.07594' },
            { text: 'code', url: 'https://github.com/THU-SAGE/syll' }
          ],
          description: 'Built an open-source personal automation agent for cross-surface execution, connecting chat interfaces, skills, memory, tool use, scheduled rituals, and GUI interaction into a practical multimodal agent system.'
        },
        {
          title: 'Latent Diffusion Model Without Variational Autoencoder',
          authors: '<strong>Minglei Shi*</strong>, Haolin Wang*, Wenzhao Zheng, Ziyang Yuan, Xiaoshi Wu, Xintao Wang, Pengfei Wan, Jie Zhou, Jiwen Lu',
          venue: 'ICLR, 2026',
          image: './images/svg.png',
          projectPage: 'https://howlin-wang.github.io/svg/',
          links: [
            { text: 'project page', url: 'https://howlin-wang.github.io/svg/' },
            { text: 'arXiv', url: 'https://arxiv.org/abs/2510.15301' },
            { text: 'code', url: 'https://github.com/shiml20/SVG' }
          ],
          description: 'We introduce SVG a novel latent diffusion model without variational autoencoders, which unleashes Self-supervised representations for Visual Generation.'
        },
        {
          title: 'DiffMoE: Dynamic Token Selection for Scalable Diffusion Transformers',
          authors: '<strong>Minglei Shi*</strong>, Ziyang Yuan*, Haotian Yang, Xintao Wang, Mingwu Zheng, Xin Tao, Wenliang Zhao, Wenzhao Zheng, Jie Zhou, Jiwen Lu, Pengfei Wan, Di Zhang, Kun Gai',
          venue: 'arXiv, 2025',
          image: './images/diffmoe.png',
          projectPage: 'https://shiml20.github.io/DiffMoE/',
          links: [
            { text: 'project page', url: 'https://shiml20.github.io/DiffMoE/' },
            { text: 'arXiv', url: 'https://arxiv.org/pdf/2503.14487' },
            { text: 'code', url: 'https://github.com/KwaiVGI/DiffMoE' }
          ],
          description: 'Proposed DiffMoE to effectively scale DiT models, achieving 3× performance with only 1× activation parameters.'
        },
        {
          title: 'FlowTurbo: Accelerating Flow-based Image Generation Models via Multi-stage Refinement',
          authors: 'Wenliang Zhao*, <strong>Minglei Shi*</strong>, Xumin Yu, Jie Zhou, Jiwen Lu',
          venue: 'IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI), 2026',
          image: './images/flowturbo_pami.jpg',
          projectPage: 'https://flowturbo.ivg-research.xyz/',
          links: [
            { text: 'IEEE Xplore', url: 'https://ieeexplore.ieee.org/document/11397502' },
            { text: 'project page', url: 'https://flowturbo.ivg-research.xyz/' },
            { text: 'arXiv', url: 'https://arxiv.org/abs/2409.18128' },
            { text: 'code', url: 'https://github.com/shiml20/FlowTurbo' }
          ],
          description: 'Extended journal version of our NeurIPS 2024 work. We propose FlowTurbo framework to accelerate flow-based models via multi-stage refinement, achieving acceleration ratio of 53.1%~58.3% on class-conditional generation and 29.8%~38.5% on text-to-image generation.'
        },
        {
          title: 'FlowTurbo: Towards Real-time Flow-Based Image Generation with Velocity Refiner',
          authors: 'Wenliang Zhao*, <strong>Minglei Shi*</strong>, Xumin Yu, Jie Zhou, Jiwen Lu',
          venue: 'NeurIPS, 2024',
          image: './images/flowturbo.png',
          projectPage: 'https://flowturbo.ivg-research.xyz/',
          links: [
            { text: 'project page', url: 'https://flowturbo.ivg-research.xyz/' },
            { text: 'arXiv', url: 'https://arxiv.org/abs/2409.18128' },
            { text: 'code', url: 'https://github.com/shiml20/FlowTurbo' }
          ],
          description: 'Developed acceleration framework for flow-based models, achieving 38.6ms/img (FID50K=3.93). This work proposes a lightweight velocity refiner and several techniques to accelerate sampling while enhancing quality.'
        },
        {
          title: 'Emulating Human-like Adaptive Vision for Efficient and Flexible Machine Visual Perception',
          authors: 'Yulin Wang, Yang Yue, Yang Yue, Huanqian Wang, Haojun Jiang, Yizeng Han, Zanlin Ni, Yifan Pu, <strong>Minglei Shi</strong>, Rui Lu, Qisen Yang, Andrew Zhao, Zhuofan Xia, Shiji Song, Gao Huang',
          venue: 'Nature Machine Intelligence, 2025',
          image: './images/nmi25.png',
          projectPage: 'https://www.arxiv.org/abs/2509.15333',
          links: [
            { text: 'arXiv', url: 'https://www.arxiv.org/abs/2509.15333' },
            { text: 'code', url: 'https://github.com/LeapLabTHU/AdaptiveNN' }
          ],
          description: 'This paper introduces the AdaptiveNN framework, which emulates the human visual system\'s active, coarse-to-fine fixation process to enable efficient, flexible, and interpretable machine perception while significantly reducing computational costs compared to traditional models that process the entire image at once.'
        },
        {
          title: 'Voidage correction method for DEM study of 3D pebble flows in a bed of cycloidal base',
          authors: 'Zirui Xia, <strong>Minglei Shi</strong>, Quan Zou, Nan Gui, Xingtuan Yang, Jiyuan Tu, Shengyao Jiang',
          venue: 'Particuology, 2024',
          image: './images/voidage-correction.png',
          projectPage: 'https://www.sciencedirect.com/science/article/abs/pii/S1674200124001111',
          links: [
            { text: 'ScienceDirect', url: 'https://www.sciencedirect.com/science/article/abs/pii/S1674200124001111' }
          ],
          description: 'A method of voidage correction for DEM-based simulation is proposed.'
        }
      ]
    }
  }
}
</script>

<style scoped>
.publications-section {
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

.equal-contribution {
  color: var(--text-body);
  margin-bottom: 25px;
  font-style: italic;
  font-size: var(--text-base);
}

.publication-item {
  display: flex;
  gap: var(--spacing-lg);
  margin-bottom: 30px;
  padding: 22px;
  background: var(--bg-card);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
  border: 1px solid var(--border-medium);
}

.publication-item:hover {
  box-shadow: var(--shadow-lg);
  transform: translateY(-3px);
  border-color: var(--border-active);
}

.pub-details {
  flex: 1;
}

.pub-title {
  font-size: 1.1em;
  font-weight: 600;
  color: var(--text-primary);
  text-decoration: none;
  transition: color 0.3s ease;
  display: block;
  margin-bottom: var(--spacing-xs);
}

.pub-title:hover {
  color: var(--primary-color);
}

.pub-authors {
  color: var(--text-body);
  line-height: 1.6;
  margin-bottom: 5px;
  font-size: var(--text-base);
}

.pub-authors :deep(strong) {
  color: var(--primary-color);
  font-weight: 600;
}

.pub-venue {
  color: var(--text-secondary);
  font-style: italic;
  margin-bottom: var(--spacing-xs);
  font-size: var(--text-base);
}

.pub-links {
  margin-bottom: 10px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.pub-link {
  display: inline-block;
  padding: 6px 14px;
  background: linear-gradient(135deg, #faf8ff 0%, #f5f3ff 100%);
  color: #9077da;
  text-decoration: none;
  border-radius: 8px;
  transition: all 0.3s ease;
  font-size: var(--text-sm);
  font-weight: 500;
  border: 1px solid #f3e8ff;
  box-shadow: 0 1px 2px rgba(139, 92, 246, 0.03);
}

.pub-link:hover {
  background: linear-gradient(135deg, #f3e8ff 0%, #e9d5ff 100%);
  color: #8b5cf6;
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(139, 92, 246, 0.15);
  border-color: #e9d5ff;
}

.pub-link::before {
  content: '';
  margin-right: 0;
}

.pub-description {
  color: var(--text-body);
  line-height: 1.7;
  font-size: var(--text-base);
}

.pub-image {
  flex-shrink: 0;
  width: 280px;
  aspect-ratio: 11 / 9;
  overflow: hidden;
  background: var(--bg-card);
}

.pub-image img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
}

.pub-image img:hover {
  transform: scale(1.02);
  box-shadow: var(--shadow-md);
}

/* 中等屏幕 (小笔记本、大平板) */
@media (max-width: 1200px) {
  .pub-image {
    width: 240px;
  }
}

/* 平板竖屏 */
@media (max-width: 992px) {
  .pub-image {
    width: 200px;
  }
}

/* 手机横屏 / 小平板 */
@media (max-width: 768px) {
  .publication-item {
    flex-direction: column;
    padding: var(--spacing-md);
  }
  
  .pub-image {
    width: 70%;
    max-width: 320px;
    margin: 0 auto;
  }
  
  .pub-title {
    font-size: 1em;
  }
  
  .pub-authors,
  .pub-venue,
  .pub-link,
  .pub-description {
    font-size: var(--text-sm);
  }
}

/* 手机竖屏 */
@media (max-width: 480px) {
  .pub-image {
    width: 75%;
    max-width: 280px;
  }
  
  .pub-title {
    font-size: 0.95em;
  }
  
  .publication-item {
    padding: var(--spacing-sm);
  }
}
</style>
