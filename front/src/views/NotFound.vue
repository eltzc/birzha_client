<script setup>
const emit = defineEmits(['change-view'])
</script>

<template>
  <div class="not-found">
    <h1 class="error-title">404</h1>
    <p class="error-message">Упс... страница не найдена</p>
    <button @click="$emit('change-view', 'home')" class="back-home">
      Вернуться на главную
    </button>
  </div>
</template>

<style scoped>
.not-found {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  min-height: 70vh;
  text-align: center;
  background: linear-gradient(to right, #f8f9fa, #e9ecef);
}

.error-title {
  font-size: 8rem;
  font-weight: 700;
  background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  text-shadow: 2px 2px 6px rgba(0,0,0,0.2);
  animation: gradient 10s ease infinite;
}

.error-message {
  font-size: 1.6rem;
  margin: 1rem 0 2rem;
  color: #34495e;
}

.back-home {
  padding: 0.8rem 1.6rem;
  border-radius: 30px;
  border: none;
  cursor: pointer;
  background: linear-gradient(to right, #4facfe, #00f2fe);
  color: #fff;
  font-weight: 600;
  box-shadow: 0 4px 12px rgba(0,0,0,0.2);
  transition: all 0.3s ease;
}

.back-home:hover {
  transform: translateY(-3px);
  box-shadow: 0 6px 18px rgba(0,0,0,0.3);
}

@keyframes gradient {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

@media (max-width: 768px) {
  .error-title {
    font-size: 5rem;
  }
  .error-message {
    font-size: 1.2rem;
  }
}
</style>
