<script>

import Header from './components/Header.vue'
import Main from './components/Main.vue'
import Footer from './components/Footer.vue'

export default {
  components: {
    Header,
    Main,
    Footer,
  },
  data() {
    return {
      showBackToTop: false
    }
  },
  mounted() {
    window.addEventListener('scroll', this.handleScroll)
  },
  beforeUnmount() {
    window.removeEventListener('scroll', this.handleScroll)
  },
  methods: {
    handleScroll() {
      this.showBackToTop = window.scrollY > 300
    },
    scrollToTop() {
      window.scrollTo({
        top: 0,
        behavior: 'smooth'
      })
    }
  }
}

</script>

<template>
    <div class="app-wrapper">
      <!-- <Header/> -->
      <Main/>
      <!-- <Footer/> -->
      
      <!-- 回到顶部按钮 -->
      <Transition name="back-to-top">
      <button
        v-if="showBackToTop"
        class="back-to-top"
        @click="scrollToTop"
        aria-label="Back to top"
      >
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
          <polyline points="18 15 12 9 6 15"></polyline>
        </svg>
      </button>
      </Transition>
    </div>
</template>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

::selection {
  color: var(--text-primary);
  background: var(--selection);
}

body {
  font-family: var(--font-sans);
  background: var(--bg-primary);
  line-height: 1.7;
  color: var(--text-body);
  font-size: var(--text-md);
  text-rendering: optimizeLegibility;
}

#app {
  min-height: 100vh;
  padding: var(--spacing-lg);
}

h1, h2, h3 {
  font-family: var(--font-serif);
  color: var(--text-primary);
  letter-spacing: -0.015em;
}

h2 {
  font-size: var(--h2-size);
  margin-bottom: var(--spacing-lg);
  font-weight: 650;
  position: relative;
  padding-bottom: var(--spacing-xs);
}

h2::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 40px;
  height: 2px;
  background: var(--primary-color);
}

a {
  color: var(--primary-color);
  text-decoration: none;
  transition: color 180ms var(--ease-out);
}

a:hover {
  color: var(--primary-hover);
}

a:focus-visible,
button:focus-visible {
  outline: 2px solid var(--primary-color);
  outline-offset: 2px;
  border-radius: 4px;
}

html {
  scroll-behavior: smooth;
}

.back-to-top {
  position: fixed;
  right: 28px;
  bottom: 28px;
  width: 44px;
  height: 44px;
  border-radius: var(--radius-full);
  background: var(--primary-color);
  border: none;
  color: #fafafc;
  cursor: pointer;
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background 180ms var(--ease-out), opacity 180ms var(--ease-out);
}

.back-to-top-enter-active,
.back-to-top-leave-active {
  transition: opacity 180ms var(--ease-out), transform 180ms var(--ease-out);
}

.back-to-top-enter-from,
.back-to-top-leave-to {
  opacity: 0;
  transform: translateY(12px);
}

.back-to-top:hover {
  background: var(--primary-hover);
}

.back-to-top:active {
  transform: translateY(1px);
}

@media (max-width: 768px) {
  #app {
    padding: var(--spacing-sm);
  }

  .back-to-top {
    right: 16px;
    bottom: 16px;
    width: 40px;
    height: 40px;
  }
}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
</style>
