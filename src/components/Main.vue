<script>
import Profile from './sections/Profile.vue'
import News from './sections/News.vue'
import Publications from './sections/Publications.vue'
import Experiments from './sections/Experiments.vue'
import Experience from './sections/Experience.vue'
import Awards from './sections/Awards.vue'
import Miscellaneous from './sections/Miscellaneous.vue'
import Photography from './sections/Photography.vue'

export default {
  components: {
    Profile,
    News,
    Publications,
    Experiments,
    Experience,
    Awards,
    Miscellaneous,
    Photography
  },
  data() {
    return {
      activeSection: 'profile',
      navItems: [
        { label: 'About', href: '#profile', id: 'profile' },
        { label: 'News', href: '#news', id: 'news' },
        { label: 'Publications', href: '#publications', id: 'publications' },
        { label: 'Experiments', href: '#experiments', id: 'experiments' },
        { label: 'Experience', href: '#experience', id: 'experience' },
        { label: 'Honors & Awards', href: '#awards', id: 'awards' },
        { label: 'Miscellaneous', href: '#misc', id: 'misc' },
        { label: 'Photography', href: '#photography', id: 'photography' },
      ]
    }
  },
  mounted() {
    const sections = document.querySelectorAll('section[id], #photography')
    this._observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          this.activeSection = entry.target.id
        }
      })
    }, { rootMargin: '-20% 0px -65% 0px' })
    sections.forEach(s => this._observer.observe(s))
  },
  beforeUnmount() {
    if (this._observer) this._observer.disconnect()
  }
}
</script>

<template>
  <div class="main-layout">
    <aside class="side-nav">
      <nav>
        <h3>Contents</h3>
        <ul>
          <li v-for="item in navItems" :key="item.href">
            <a :href="item.href" :class="{ active: activeSection === item.id }">{{ item.label }}</a>
          </li>
        </ul>
      </nav>
    </aside>
    <main class="content-area">
      <section id="profile" class="content-section">
        <Profile/>
      </section>
      
      <section id="news" class="content-section">
        <News/>
      </section>

      <section id="publications" class="content-section">
        <Publications/>
      </section>

      <section id="experiments" class="content-section">
        <Experiments/>
      </section>
      
      <section id="experience" class="content-section">
        <Experience/>
      </section>
      
      <section id="awards" class="content-section">
        <Awards/>
      </section>
      
      <section id="misc" class="content-section">
        <Miscellaneous/>
      </section>
      
      <!-- 摄影作品独立模块 -->
      <Photography/>
    </main>
  </div>
</template>

<style scoped>
.main-layout {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0px 24px 80px;
  display: flex;
  flex-direction: row;
  gap: 32px;
  align-items: flex-start;
}

.side-nav {
  width: 220px;
  flex-shrink: 0;
  background: var(--bg-card);
  border-radius: var(--radius-sm);
  padding: 24px 16px;
  border: none;
  position: sticky;
  top: 20px;
  max-height: calc(100vh - 40px);
  overflow-y: auto;
}

.side-nav h3 {
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 0.3px;
  color: var(--text-primary);
  margin-bottom: 12px;
  text-transform: uppercase;
}

.side-nav ul {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.side-nav li a {
  color: var(--text-secondary);
  text-decoration: none;
  font-size: 14px;
  line-height: 1.5;
  display: block;
  padding: 4px 8px;
  border-radius: 4px;
  transition: all 0.2s ease;
}

.side-nav li a:hover {
  color: var(--primary-color);
  background: var(--bg-hover);
  text-decoration: none;
}

.side-nav li a.active {
  color: var(--primary-color);
  background: var(--bg-hover);
  font-weight: 600;
  border-left: 2px solid var(--primary-color);
  padding-left: 6px;
}

.content-area {
  flex: 1;
  min-width: 0;
  padding: 0;
}

.content-section {
  margin-bottom: 5px;
  padding: 2px 40px;
  background: var(--bg-card);
  border-radius: 0;
  border: none;
}

.content-section:last-of-type {
  margin-bottom: 0;
}

@media (max-width: 992px) {
  .main-layout {
    flex-direction: column;
    padding: 28px 16px 64px;
  }

  .side-nav {
    position: static;
    height: auto;
    width: 100%;
    padding: 22px;
  }

  .content-section {
    padding: 24px;
  }
}

@media (max-width: 768px) {
  .main-layout {
    padding: 20px 12px 48px;
  }

  .side-nav {
    padding: 16px;
  }

  .content-section {
    padding: 18px;
  }
  
  .content-section h2 {
    font-size: 1.5em;
  }
}

@media (max-width: 480px) {
  .main-layout {
    padding: 16px 8px 40px;
  }

  .side-nav {
    padding: 12px;
  }

  .content-section {
    padding: 14px;
  }
  
  .content-section h2 {
    font-size: 1.3em;
  }
}

</style>
