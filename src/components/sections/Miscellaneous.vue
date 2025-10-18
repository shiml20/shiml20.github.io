<template>
  <div class="misc-section">
    <h2>Miscellaneous</h2>
    <div class="card">
      <p>
        <strong>Interests:</strong> Basketball, Rubik's Cube, Photography<br>
        <strong>Sports:</strong> Regular participant in Tsinghua sports competitions including "Last Kick", "Purple Summit", and "Ma Yuehan Cup" tournaments
      </p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Miscellaneous'
}
</script>

<style scoped>
.misc-section {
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

.card p {
  color: #4c4464;
  line-height: 1.7;
  margin: 8px 0;
  font-size: 15px;
}

.card p strong {
  color: #a78bfa;
  font-weight: 600;
}
</style>
