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
.profile-section {
  margin-bottom: 0.5rem;
}

.profile-content {
  display: flex;
  gap: clamp(24px, 4vw, 48px);
  padding: 8px 0 12px;
  align-items: flex-start;
}

.profile-text {
  flex: 1;
  min-width: 0;
}

.profile-text :deep(strong) {
  color: var(--text-primary);
  font-weight: 600;
}

.profile-text a :deep(strong) { color: inherit; }

.name {
  font-family: var(--font-serif);
  color: var(--text-primary);
  font-weight: 650;
  font-size: clamp(2rem, 3.6vw, 2.8rem);
  text-align: left;
  margin: 0 0 0.45rem;
  line-height: 1.2;
  overflow-wrap: anywhere;
}

.title {
  font-family: var(--font-serif);
  color: var(--text-secondary);
  font-weight: 450;
  font-size: 1.05rem;
  text-align: left;
  margin: 0 0 1.25rem;
}

.profile-text p:not(.title) {
  color: var(--text-body);
  line-height: 1.75;
  margin-bottom: 1rem;
  font-size: var(--text-md);
  overflow-wrap: anywhere;
}

.contact-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem 0.15rem;
  align-items: center;
  margin-top: 1.25rem;
  font-size: var(--text-base);
}

.separator {
  color: var(--text-secondary);
  margin: 0 0.35rem;
}

.contact-item {
  color: var(--primary-color);
  cursor: pointer;
  transition: color 160ms var(--ease-out);
  position: relative;
  display: inline-block;
  padding: 4px 6px;
  font-weight: 500;
  text-decoration: none;
}

.contact-item:hover {
  color: var(--primary-hover);
  text-decoration: underline;
  text-underline-offset: .2em;
}

.contact-item.copied {
  color: var(--primary-hover);
  font-weight: 600;
}

.contact-tooltip {
  visibility: hidden;
  opacity: 0;
  position: absolute;
  top: calc(100% + 6px);
  left: 50%;
  transform: translateX(-50%);
  background: var(--text-primary);
  color: #fafafc;
  padding: 6px 10px;
  border-radius: var(--radius-sm);
  font-size: var(--text-xs);
  white-space: nowrap;
  transition: opacity 160ms var(--ease-out);
  z-index: 1000;
  pointer-events: none;
}

.contact-item:hover .contact-tooltip,
.contact-item:focus-visible .contact-tooltip {
  visibility: visible;
  opacity: 1;
}

.profile-image {
  flex-shrink: 0;
  width: min(25%, 192px);
}

.profile-image img {
  width: 100%;
  border-radius: var(--radius-full);
  border: 1px solid var(--border-medium);
  display: block;
}

@media (max-width: 768px) {
  .profile-content {
    flex-direction: column-reverse;
    align-items: center;
    gap: 24px;
    text-align: left;
  }

  .name,
  .title {
    text-align: center;
  }

  .profile-image {
    width: 160px;
  }

  .contact-links {
    justify-content: center;
  }
}

@media (max-width: 480px) {
  .name {
    font-size: 1.55rem;
  }

  .profile-image {
    width: 136px;
  }

  .separator {
    display: none;
  }

  .contact-item {
    border: 1px solid var(--border-medium);
    border-radius: 999px;
    padding: 6px 12px;
    margin: 2px;
  }
}
</style>
