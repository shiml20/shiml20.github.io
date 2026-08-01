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
          title: '<strong>Future Scholar Scholarship</strong> (For Ph.D with high academic potential)' ,
          date: '2025'
        },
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
          date: '2023'
        },
        {
          title: '<strong>Wang Dazhong Scholarship</strong> (Top 1 in Dep. of Automation of Tsinghua)',
          date: '2023'
        },
        {
          title: '<strong>Outstanding Comprehensive Scholarship</strong> (Top 5% in Dep. of Automation of Tsinghua)',
          date: '2022'
        }
      ],
      otherAwards: [
        {
          title: 'Merit Student, Tsinghua University',
          date: '2026'
        },
        {
          title: 'Outstanding undergraduate graduate of Beijing',
          date: '2025'
        },
        {
          title: 'Outstanding Participant, Tsinghua Lin Feng Development Program',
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
        // {
        //   title: 'Outstanding Communist Party Member, Dept. of Automation',
        //   date: '2024'
        // },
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
        },
        {
          title: 'He Dongchang Scholarship',
          date: '2021'
        },
        {
          title: 'Love Reading Scholarship',
          date: '2021'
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
  margin: var(--spacing-lg) 0;
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
  border: 1px solid var(--border-medium);
}

.card:hover {
  box-shadow: var(--shadow-lg);
  transform: translateY(-3px);
  border-color: var(--border-active);
}

h3 {
  margin-top: 0;
  margin-bottom: var(--spacing-lg);
  color: var(--text-primary);
  font-size: var(--h3-size);
  font-weight: 600;
  padding-bottom: var(--spacing-xs);
  border-bottom: 2px solid var(--primary-color);
}

.award-item {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin: 10px 0;
  padding: 10px 0;
  border-bottom: 1px solid var(--border-medium);
  transition: all 0.3s ease;
  font-size: var(--text-base);
}

.award-item:hover {
  padding-left: var(--spacing-xs);
  border-left: 3px solid var(--primary-color);
}

.award-item:last-child {
  border-bottom: none;
}

.award-title {
  flex: 1;
  font-weight: 500;
  color: var(--text-body);
  transition: color 0.3s ease;
}

.award-item:hover .award-title {
  color: var(--text-primary);
}

.award-title :deep(strong) {
  color: var(--primary-color);
  font-weight: 600;
}

.award-date {
  flex-shrink: 0;
  margin-left: var(--spacing-lg);
  color: var(--text-secondary);
  font-style: italic;
  font-weight: 600;
  white-space: nowrap;
  transition: color 0.3s ease;
  font-size: var(--text-base);
}

.award-item:hover .award-date {
  color: var(--primary-color);
}

@media (max-width: 768px) {
  .card {
    padding: var(--spacing-md);
  }
  
  .award-item {
    flex-direction: column;
    gap: 6px;
    align-items: flex-start;
  }
  
  .award-title {
    font-size: var(--text-sm);
  }
  
  .award-date {
    margin-left: 0;
    font-size: var(--text-xs);
  }
  
  h3 {
    font-size: var(--text-lg);
  }
}

@media (max-width: 480px) {
  .card {
    padding: var(--spacing-sm);
  }
  
  .award-title {
    font-size: var(--text-xs);
  }
  
  .award-date {
    font-size: 0.7em;
  }
  
  h3 {
    font-size: var(--text-md);
  }
}
</style>
