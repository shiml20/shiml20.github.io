<script>
import Profile from './sections/Profile.vue'
import News from './sections/News.vue'
import Publications from './sections/Publications.vue'
import Experience from './sections/Experience.vue'
import Awards from './sections/Awards.vue'
import Miscellaneous from './sections/Miscellaneous.vue'
import Photography from './sections/Photography.vue'

export default {
  components: {
    Profile,
    News,
    Publications,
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
  max-width: 1120px;
  margin: 0 auto;
  padding: 12px 24px 80px;
  display: flex;
  flex-direction: row;
  gap: 40px;
  align-items: flex-start;
}

.side-nav {
  width: 200px;
  flex-shrink: 0;
  padding: 8px 0 24px;
  position: sticky;
  top: 20px;
  max-height: calc(100vh - 40px);
  overflow-y: auto;
  background: transparent;
  border: none;
}

.side-nav h3 {
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 650;
  letter-spacing: 0.08em;
  color: var(--text-secondary);
  margin-bottom: 14px;
  text-transform: uppercase;
}

.side-nav ul {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.side-nav li a {
  color: var(--text-secondary);
  text-decoration: none;
  font-family: var(--font-sans);
  font-size: 14px;
  line-height: 1.45;
  display: block;
  padding: 7px 10px;
  border-radius: var(--radius-sm);
  border-left: 2px solid transparent;
  transition: color 160ms var(--ease-out), background 160ms var(--ease-out), border-color 160ms var(--ease-out);
}

.side-nav li a:hover {
  color: var(--primary-color);
  background: var(--bg-hover);
}

.side-nav li a.active {
  color: var(--primary-hover);
  background: var(--bg-hover);
  font-weight: 600;
  border-left-color: var(--primary-color);
}

.content-area {
  flex: 1;
  min-width: 0;
  padding: 0;
}

.content-section {
  margin-bottom: 2.4rem;
  padding: 0;
  background: transparent;
  border: none;
}

.content-section:last-of-type {
  margin-bottom: 0;
}

@media (max-width: 992px) {
  .main-layout {
    flex-direction: column;
    padding: 8px 16px 64px;
    gap: 12px;
  }

  .side-nav {
    position: static;
    width: 100%;
    max-height: none;
    padding: 0 0 8px;
    border-bottom: 1px solid var(--border-medium);
  }

  .side-nav ul {
    flex-direction: row;
    flex-wrap: wrap;
    gap: 4px 2px;
  }

  .side-nav li a {
    border-left: none;
    border-bottom: 2px solid transparent;
    padding: 6px 10px;
  }

  .side-nav li a.active {
    border-left: none;
    border-bottom-color: var(--primary-color);
  }
}

@media (max-width: 768px) {
  .main-layout {
    padding: 4px 12px 48px;
  }

  .content-section h2 {
    font-size: 1.4em;
  }
}

@media (max-width: 480px) {
  .main-layout {
    padding: 0 8px 40px;
  }

  .content-section h2 {
    font-size: 1.25em;
  }
}
</style>
