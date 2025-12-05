<!-- src/views/HomeView.vue -->
<template>
  <section class="hero">
    <div class="hero-content">
      <h2>Биржа Фриланс-Услуг: Найдите своего идеального специалиста!</h2>
      <p>Соединяем заказчиков с проверенными исполнителями для решения любых задач.</p>
    </div>
  </section>
</template>

<script setup>
defineEmits(['change-view']);

const services = [
  { title: 'Веб-разработка', image: '/Images/web.jpg' },
  { title: 'Дизайн', image: '/Images/design.jpg' },
  { title: 'Маркетинг', image: '/Images/marketing.jpg' }
];
</script>

<style scoped>
.hero {
  background: url('/Images/cover.jpg') center/cover no-repeat;
  color: #fff;
  text-align: center;
  padding: 120px 20px;
  position: relative;
  /* margin-bottom: 50px; */
  height: 70vh;
  min-height: 600px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.hero::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, rgba(0,0,0,0.6) 0%, rgba(0,0,0,0.3) 100%);
  z-index: 1;
}

.hero-content {
  position: relative;
  z-index: 2;
  max-width: 800px;
}

.hero h2 {
  font-size: 3rem;
  margin-bottom: 1.5rem;
  text-shadow: 0 2px 10px rgba(0,0,0,0.5);
  animation: fadeInDown 1s ease;
}

.hero p {
  font-size: 1.4rem;
  margin-bottom: 2rem;
  text-shadow: 0 1px 5px rgba(0,0,0,0.5);
  animation: fadeInUp 1.2s ease;
}

.btn {
  background: linear-gradient(to right, #4facfe, #00f2fe);
  color: #fff;
  padding: 1.2rem 2.5rem;
  border: none;
  border-radius: 50px;
  cursor: pointer;
  transition: all 0.4s ease;
  box-shadow: 0 5px 20px rgba(0,0,0,0.3);
  font-weight: 600;
  letter-spacing: 1px;
  animation: fadeInUp 1.4s ease;
}

.btn:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 30px rgba(0,0,0,0.5);
}

.services-section {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.services-section h2 {
  font-size: 2.5rem;
  text-align: center;
  margin-bottom: 2.5rem;
  background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  animation: gradient 15s ease infinite;
}

.service-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 2.5rem;
  margin-top: 2rem;
}

.service-card {
  perspective: 1000px;
}

.service-card-inner {
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 5px 20px rgba(0,0,0,0.08);
  padding: 2.5rem;
  text-align: center;
  transition: all 0.6s ease;
  transform-style: preserve-3d;
  position: relative;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 1rem;
}

.service-card:hover .service-card-inner {
  transform: rotateY(10deg) rotateX(5deg);
  box-shadow: 0 15px 35px rgba(0,0,0,0.15);
}

.service-icon {
  width: 120px;
  height: 120px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: #f0f7ff;
  margin-bottom: 1.5rem;
  overflow: hidden;
}

.service-icon img {
  width: 80px;
  height: auto;
  transition: transform 0.5s ease;
}

.service-card:hover .service-icon img {
  transform: scale(1.2);
}

@keyframes fadeInDown {
  from {
    opacity: 0;
    transform: translateY(-30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes gradient {
  0% {
    background-position: 0% 50%;
  }
  50% {
    background-position: 100% 50%;
  }
  100% {
    background-position: 0% 50%;
  }
}

@media (max-width: 768px) {
  .hero h2 {
    font-size: 2.2rem;
  }
  
  .hero p {
    font-size: 1.1rem;
  }
  
  .btn {
    padding: 1rem 2rem;
    font-size: 0.9rem;
  }
  
  .service-grid {
    gap: 1.5rem;
  }
}
</style>