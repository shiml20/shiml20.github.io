export const publications = [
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
