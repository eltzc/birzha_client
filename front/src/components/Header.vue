<script setup>
defineProps({
  user: Object,
  isAdmin: Boolean,
  onLogout: Function
})

const emit = defineEmits(['change-view'])
</script>

<template>
  <header>
    <div class="header-container">
      <h1>Биржа услуг "Мечта"</h1>
      <nav>
        <a href="#" @click.prevent="$emit('change-view', 'home')">Главная</a>
        <a href="#" @click.prevent="$emit('change-view', 'about')">О нас</a>
        <a href="#" @click.prevent="$emit('change-view', 'services')">Услуги</a>
        <a href="#" @click.prevent="$emit('change-view', 'portfolio')">Портфолио</a>
        <a href="#" @click.prevent="$emit('change-view', 'contacts')">Контакты</a>
        <a href="#" @click.prevent="$emit('change-view', 'rate')">Оценка услуг</a>
        
        <!-- Кнопки аутентификации -->
        <div class="auth-buttons" v-if="user">
          <span class="user-greeting">Привет, {{ user.username }}</span>
          <button @click="$emit('change-view', 'admin')" v-if="isAdmin" class="admin-btn">Админка</button>
          <button @click="onLogout" class="logout-btn">Выйти</button>
        </div>
        <div class="auth-buttons" v-else>
          <button @click="$emit('change-view', 'login')" class="auth-btn">Войти</button>
          <button @click="$emit('change-view', 'register')" class="auth-btn register-btn">Регистрация</button>
        </div>
      </nav>
    </div>
  </header>
</template>

<style scoped>
header {
  background: linear-gradient(to right, #2c3e50, #1a2530);
  color: #fff;
  padding: 1.5rem 0;
  text-align: center;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.25);
  position: sticky;
  top: 0;
  z-index: 1000;
}

.header-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

h1 {
  font-size: 2.8rem;
  margin-bottom: 0.8rem;
  text-shadow: 2px 2px 6px rgba(0, 0, 0, 0.4);
  background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  animation: gradient 15s ease infinite;
}

nav {
  display: flex;
  justify-content: center;
  flex-wrap: wrap;
  gap: 1.2rem;
}

nav a {
  color: #fff;
  text-decoration: none;
  padding: 0.7rem 1.2rem;
  border-radius: 30px;
  background: rgba(255, 255, 255, 0.1);
  transition: all 0.4s ease;
  box-shadow: 0 3px 8px rgba(0, 0, 0, 0.15);
  font-weight: 500;
  letter-spacing: 0.5px;
}

nav a:hover {
  background: rgba(255, 255, 255, 0.25);
  transform: translateY(-3px);
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.25);
}

.auth-buttons {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-left: 20px;
}

.user-greeting {
  color: #fff;
  font-weight: 500;
}

.auth-btn, .logout-btn, .admin-btn {
  background: rgba(255, 255, 255, 0.15);
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 20px;
  cursor: pointer;
  transition: all 0.3s;
  font-weight: 500;
}

.auth-btn:hover, .logout-btn:hover, .admin-btn:hover {
  background: rgba(255, 255, 255, 0.3);
}

.register-btn {
  background: rgba(79, 172, 254, 0.3);
}

.logout-btn {
  background: rgba(231, 76, 60, 0.3);
}

.admin-btn {
  background: rgba(46, 204, 113, 0.3);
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
  h1 {
    font-size: 2.2rem;
  }
  
  nav {
    gap: 0.8rem;
  }
  
  nav a {
    padding: 0.5rem 1rem;
    font-size: 0.9rem;
  }
  
  .auth-buttons {
    margin-left: 10px;
  }
}
</style>