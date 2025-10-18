<template>
  <div class="news-section">
    <h2>News</h2>
    <div class="card">
      <div class="news-item" v-for="(item, index) in newsItems" :key="index">
        <span class="news-date">{{ item.date }}</span>
        <span class="news-content">{{ item.content }}</span>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'News',
  data() {
    return {
      newsItems: [
        {
          date: '2025-06',
          content: 'Graduated from Tsinghua University.'
        },
        {
          date: '2025-03',
          content: 'DiffMoE is released. A nice academic journey with co-authors.'
        },
        {
          date: '2024-09',
          content: 'FlowTurbo is accepted to NeurIPS 2024. A nice academic journey with Wenliang Zhao.'
        },
        {
          date: '2024-06',
          content: 'One Paper is accepted to Particuology. A memorable start with Zirui Xia and Quan Zou.'
        }
      ]
    }
  }
}
</script>

<style scoped>
.news-section {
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

.card {
  background: #ffffff;
  border-radius: 12px;
  padding: 22px;
  box-shadow: 0 2px 8px rgba(167, 139, 250, 0.12);
  transition: all 0.3s ease;
  border: 1px solid #ede9fe;
}

.card:hover {
  box-shadow: 0 8px 20px rgba(167, 139, 250, 0.2);
  transform: translateY(-3px);
  border-color: #a78bfa;
}

.news-item {
  display: flex;
  margin: 8px 0;
  padding: 8px;
  border-radius: 6px;
  transition: all 0.3s ease;
  font-size: 14px;
}

.news-item:hover {
  background: rgba(167, 139, 250, 0.08);
  transform: translateX(5px);
}

.news-date {
  flex-shrink: 0;
  font-weight: 700;
  color: #a78bfa;
  margin-right: 12px;
  min-width: 75px;
  font-size: 14px;
}

.news-content {
  flex: 1;
  color: #4c4464;
  line-height: 1.6;
  font-size: 14px;
}
</style>
