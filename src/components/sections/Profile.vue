<template src="../../content/profile.html"></template>

<script>
export default {
  name: 'Profile',
  data() {
    return {
      copiedWeChat: false
    }
  },
  methods: {
    copyToClipboard(text) {
      navigator.clipboard.writeText(text).then(() => {
        this.copiedWeChat = true
        setTimeout(() => { this.copiedWeChat = false }, 2000)
      }).catch(err => {
        console.error('Failed to copy: ', err)
      })
    }
  }
}
</script>

<style scoped>
.title {
  font-family: 'Georgia', 'Palatino', 'Times New Roman', serif;
  color: var(--text-primary);
  font-weight: 300;
  font-size: 1em;
  text-align: center;
  margin-bottom: var(--spacing-lg);
}

.profile-container {
  background: rgba(255, 255, 255, 0.95);
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-md);
  backdrop-filter: blur(10px);
  padding: 35px;
  max-width: 800px;
  margin: 0 auto;
}

.profile-content {
  display: flex;
  gap: 60px;
  padding: 35px ;
  align-items: flex-start;
}

.profile-text {
  flex: 1;
}

.profile-text :deep(strong) {
  color: var(--primary-color);
  font-weight: 600;
}

.name {
  font-family: 'Georgia', 'Palatino', 'Times New Roman', serif;
  color: var(--text-primary);
  font-weight: 700;
  font-size: 2em;
  text-align: center;
  /* margin-top: 20px; */
  margin-bottom: var(--spacing-lg);
  word-break: keep-all;
  overflow-wrap: normal;
}

.profile-text p {
  color: var(--text-body);
  line-height: 1.7;
  margin-bottom: var(--spacing-lg);
  font-size: var(--text-md);
}

.contact-links {
  text-align: center;
  margin-top: var(--spacing-lg);
  font-size: var(--text-base);
}

.separator {
  color: var(--text-secondary);
  margin: 0 var(--spacing-xs);
}

.contact-item {
  color: var(--text-body);
  cursor: pointer;
  transition: color 0.3s ease;
  position: relative;
  display: inline-block;
  padding: 4px var(--spacing-xs);
  font-weight: 500;
  text-decoration: none;
}

.contact-item:hover {
  color: var(--primary-color);
}

.contact-item.copied {
  color: #16a34a;
  font-weight: 600;
}

.contact-tooltip {
  visibility: hidden;
  opacity: 0;
  position: absolute;
  top: 100%;
  left: 50%;
  transform: translateX(-50%);
  background: rgba(59, 44, 95, 0.95);
  color: white;
  padding: 6px var(--spacing-sm);
  border-radius: var(--radius-sm);
  font-size: var(--text-xs);
  white-space: nowrap;
  transition: opacity 0.3s ease;
  margin-top: var(--spacing-xs);
  z-index: 1000;
  box-shadow: var(--shadow-md);
}

.contact-tooltip::before {
  content: '';
  position: absolute;
  bottom: 100%;
  left: 50%;
  transform: translateX(-50%);
  border: 6px solid transparent;
  border-bottom-color: rgba(59, 44, 95, 0.95);
}

.contact-item:hover .contact-tooltip {
  visibility: visible;
  opacity: 1;
}

.profile-image {
  flex-shrink: 0;
  width: 230px;
}

.profile-image img {
  width: 100%;
  border-radius: var(--radius-full);
  box-shadow: var(--shadow-lg);
  transition: all 0.4s ease;
}

.profile-image img:hover {
  transform: scale(1.04);
  box-shadow: var(--shadow-xl);
}

@media (max-width: 768px) {
  .profile-content {
    flex-direction: column;
    align-items: center;
  }
  
  .profile-image {
    width: 180px;
  }
  
  .name {
    font-size: 1.8em;
    text-align: center;
  }
  
  .bio {
    font-size: var(--text-base);
    text-align: center;
  }
  
  .contacts {
    justify-content: center;
  }
}

@media (max-width: 480px) {
  .name {
    font-size: 1.5em;
  }
  
  .bio {
    font-size: var(--text-sm);
  }
  
  .profile-image {
    width: 150px;
  }
}
</style>
