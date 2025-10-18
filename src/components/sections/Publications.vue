<template>
  <div class="publications-section">
    <h2>Publications</h2>
    <p class="equal-contribution">* equal contribution</p>
    
    <div class="publication-item" v-for="(pub, index) in publications" :key="index">
      <div class="pub-image">
        <img :src="pub.image" :alt="pub.title" />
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
          description: 'Developed acceleration framework for diffusion models, achieving 38.6ms/img (FID50K=3.93).'
        },
        {
          title: 'Emulating Human-like Adaptive Vision for Efficient and Flexible Machine Visual Perception',
          authors: 'Yulin Wang, Yang Yue, Yang Yue, Huanqian Wang, Haojun Jiang, Yizeng Han, Zanlin Ni, Yifan Pu, <strong>Minglei Shi</strong>, Rui Lu, Qisen Yang, Andrew Zhao, Zhuofan Xia, Shiji Song, Gao Huang',
          venue: 'arXiv, 2025',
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
  color: #3b2c5f;
  font-size: 1.8em;
  margin-bottom: 20px;
  font-weight: 700;
  position: relative;
  padding-bottom: 8px;
}

h2::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 50px;
  height: 3px;
  background: #a78bfa;
  border-radius: 2px;
}

.equal-contribution {
  color: #4c4464;
  margin-bottom: 25px;
  font-style: italic;
  font-size: 14px;
}

.publication-item {
  display: flex;
  gap: 20px;
  margin-bottom: 30px;
  padding: 22px;
  background: #ffffff;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(167, 139, 250, 0.12);
  transition: all 0.3s ease;
  border: 1px solid #ede9fe;
}

.publication-item:hover {
  box-shadow: 0 8px 20px rgba(167, 139, 250, 0.2);
  transform: translateY(-3px);
  border-color: #a78bfa;
}

.pub-image {
  flex-shrink: 0;
  width: 200px;
}

.pub-image img {
  width: 100%;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(167, 139, 250, 0.15);
  transition: all 0.3s ease;
}

.pub-image img:hover {
  transform: scale(1.05);
  box-shadow: 0 8px 20px rgba(167, 139, 250, 0.25);
}

.pub-details {
  flex: 1;
}

.pub-title {
  font-size: 1.1em;
  font-weight: 600;
  color: #3b2c5f;
  text-decoration: none;
  transition: color 0.3s ease;
  display: block;
  margin-bottom: 8px;
}

.pub-title:hover {
  color: #a78bfa;
}

.pub-authors {
  color: #4c4464;
  line-height: 1.6;
  margin-bottom: 5px;
  font-size: 14px;
}

.pub-authors :deep(strong) {
  color: #a78bfa;
  font-weight: 600;
}

.pub-venue {
  color: #6b5c7a;
  font-style: italic;
  margin-bottom: 8px;
  font-size: 14px;
}

.pub-links {
  margin-bottom: 10px;
}

.pub-link {
  color: #a78bfa;
  text-decoration: none;
  margin-right: 12px;
  transition: color 0.3s ease;
  font-size: 14px;
}

.pub-link:hover {
  color: #8b5cf6;
}

.pub-link::before {
  content: '/ ';
  color: #6b5c7a;
  margin-right: 4px;
}

.pub-link:first-child::before {
  content: '';
  margin-right: 0;
}

.pub-description {
  color: #4c4464;
  line-height: 1.7;
  font-size: 14px;
}

@media (max-width: 768px) {
  .publication-item {
    flex-direction: column;
  }
  
  .pub-image {
    width: 100%;
  }
}
</style>
