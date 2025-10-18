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
      <button 
        class="back-to-top" 
        @click="scrollToTop"
        v-show="showBackToTop"
      >
        ↑
      </button>
    </div>
</template>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
  background: linear-gradient(135deg, #f5f3ff 0%, #ede9fe 100%);
  line-height: 1.6;
  color: #4c4464;
  font-size: 15px;
}

#app {
  min-height: 100vh;
  padding: 20px;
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

a {
  color: #a78bfa;
  text-decoration: none;
  transition: all 0.3s ease;
}

a:hover {
  color: #8b5cf6;
}

html {
  scroll-behavior: smooth;
}
</style>