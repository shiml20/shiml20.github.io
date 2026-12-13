<template src="../../content/miscellaneous.html"></template>

<script>
export default {
  name: 'Miscellaneous'
}
</script>

<style scoped>
.misc-section {
  margin-bottom: 0.5rem;
}

.card {
  background: transparent;
  border: none;
  box-shadow: none;
  border-radius: 0;
  padding: 0;
}

.card p {
  color: var(--text-body);
  line-height: 1.75;
  margin: 0;
  font-size: var(--text-md);
}

.card p :deep(strong),
.card p strong {
  color: var(--primary-color);
  font-weight: 600;
}

.card p :deep(a),
.card p a {
  color: var(--primary-color);
  text-decoration: underline;
  text-underline-offset: 0.18em;
}

.card p :deep(a:hover),
.card p a:hover {
  color: var(--primary-hover);
}
</style>
