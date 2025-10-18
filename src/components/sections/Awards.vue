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

<script>
export default {
  name: 'Awards',
  data() {
    return {
      scholarships: [
        {
          title: '<strong>Tsinghua University Special Scholarship</strong> (Highest honor at Tsinghua University)',
          date: '2024'
        },
        {
          title: '<strong>National Scholarship</strong> (Top 2% in Tsinghua)',
          date: '2024'
        },
        {
          title: '<strong>Zheng Weimin Scholarship</strong> (Top 2% in Dep. of Automation)',
          date: '2024'
        },
        {
          title: '<strong>Wang Dazhong Scholarship</strong> (Top 1 in Dep. of Automation of Tsinghua)',
          date: '2023'
        },
        {
          title: '<strong>Outstanding Comprehensive Scholarship</strong> (Top 5% in Dep. of Automation of Tsinghua)',
          date: '2022'
        },
        {
          title: '<strong>Love Reading Scholarship</strong>',
          date: '2021'
        }
      ],
      otherAwards: [
        {
          title: 'Outstanding Participant, Tsinghua LinFeng Development Program',
          date: '2024'
        },
        {
          title: 'Five-Star Volunteer Award, Tsinghua University',
          date: '2024'
        },
        {
          title: 'Best Creative Team Award, Beijing Youth Digital Innovation Competition',
          date: '2024'
        },
        {
          title: 'Excellent Design Award, Interdisciplinary Training Project',
          date: '2024'
        },
        {
          title: 'Outstanding Communist Party Member, Dept. of Automation',
          date: '2024'
        },
        {
          title: 'Person of the Year, Dept. of Automation',
          date: '2023'
        },
        {
          title: 'First Prize, Tsinghua Software Design Competition',
          date: '2023'
        },
        {
          title: 'Gold Medal, Social Practice Program',
          date: '2023'
        }
      ]
    }
  }
}
</script>

<style scoped>
.awards-section {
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
  margin: 18px 0;
  box-shadow: 0 2px 8px rgba(167, 139, 250, 0.12);
  transition: all 0.3s ease;
  border: 1px solid #ede9fe;
}

.card:hover {
  box-shadow: 0 8px 20px rgba(167, 139, 250, 0.2);
  transform: translateY(-3px);
  border-color: #a78bfa;
}

h3 {
  margin-top: 0;
  margin-bottom: 18px;
  color: #3b2c5f;
  font-size: 1.25em;
  font-weight: 600;
  padding-bottom: 8px;
  border-bottom: 2px solid #a78bfa;
}

.award-item {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin: 10px 0;
  padding: 10px 0;
  border-bottom: 1px solid #ede9fe;
  transition: all 0.3s ease;
  font-size: 14px;
}

.award-item:hover {
  padding-left: 8px;
  border-left: 3px solid #a78bfa;
}

.award-item:last-child {
  border-bottom: none;
}

.award-title {
  flex: 1;
  font-weight: 500;
  color: #4c4464;
  transition: color 0.3s ease;
}

.award-item:hover .award-title {
  color: #3b2c5f;
}

.award-title :deep(strong) {
  color: #a78bfa;
  font-weight: 600;
}

.award-date {
  flex-shrink: 0;
  margin-left: 18px;
  color: #6b5c7a;
  font-style: italic;
  font-weight: 600;
  white-space: nowrap;
  transition: color 0.3s ease;
  font-size: 14px;
}

.award-item:hover .award-date {
  color: #a78bfa;
}
</style>
