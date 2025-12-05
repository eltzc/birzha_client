<!-- src/App.vue -->
<script setup>
import { ref, computed, onMounted, inject } from 'vue'
import Header from './components/Header.vue'
import Footer from './components/Footer.vue'
import HomeView from './views/HomeView.vue'
import AboutView from './views/AboutView.vue'
import ServicesView from './views/ServicesView.vue'
import PortfolioView from './views/PortfolioView.vue'
import ContactsView from './views/ContactsView.vue'
import RateView from './views/RateView.vue'
import NotFound from './views/NotFound.vue'


const token = ref(localStorage.getItem('token') || null)
const user = ref(JSON.parse(localStorage.getItem('user')) || null)
const currentView = ref('home')

const loginData = ref({ username: '', password: '' })
const registerData = ref({ username: '', email: '', password: '' })

const isAdmin = computed(() => user.value?.is_staff || false)
const api = inject('api')

const logout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('user')
  token.value = null
  user.value = null
  currentView.value = 'home'
}

const validViews = [
  'home',
  'about',
  'services',
  'portfolio',
  'contacts',
  'rate',
  'login',
  'register'
]

const handleLogin = async () => {
  try {
    // Получаем токен
    const tokenResponse = await api.post('/auth/token/', {
      username: loginData.value.username,
      password: loginData.value.password
    })
    const accessToken = tokenResponse.data.access
    localStorage.setItem('token', accessToken)
    token.value = accessToken

    // Получаем данные пользователя
    const userResponse = await api.get('/auth/user/')
    const dat = userResponse.data
    const userData = {
      id: dat.id,
      username: dat.username,
      email: dat.email,
      is_staff: dat.is_staff
    }
    localStorage.setItem('user', JSON.stringify(userData))
    user.value = userData

    currentView.value = 'home'
    loginData.value = { username: '', password: '' }
  } catch (error) {
    console.error('Login error:', error)
    const errorMsg = error.response?.data?.detail ||
                     error.response?.data?.error ||
                     error.message ||
                     'Ошибка авторизации'
    alert(`Ошибка авторизации: ${errorMsg}`)
  }
}

const handleRegister = async () => {
  try {
    await api.post('/auth/register/', {
      username: registerData.value.username,
      email: registerData.value.email,
      password: registerData.value.password
    })

    // Автоматический вход после регистрации
    loginData.value.username = registerData.value.username
    loginData.value.password = registerData.value.password
    await handleLogin()
  } catch (error) {
    console.error('Registration error:', error)
    const errorMsg = error.response?.data?.detail?.join?.(', ') ||
                     error.response?.data?.non_field_errors?.join?.(', ') ||
                     error.response?.data?.error ||
                     JSON.stringify(error.response?.data) ||
                     'Ошибка регистрации'
    alert(`Ошибка регистрации: ${errorMsg}`)
  }
}

const scrollToTop = () => {
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// ✅ Если путь не "/", показываем 404
onMounted(() => {
  const path = window.location.pathname
  if (path !== '/') {
    currentView.value = '404'
  }
})

// Проверка токена при загрузке приложения
onMounted(() => {
  if (token.value) {
    api.get('/auth/user/')
      .then(response => {
        const userData = {
          id: response.data.id,
          username: response.data.username,
          email: response.data.email,
          is_staff: response.data.is_staff
        }
        localStorage.setItem('user', JSON.stringify(userData))
        user.value = userData
      })
      .catch(() => {
        logout()
      })
  }
})
</script>

<template>
  <div class="app">
    <Header 
      @change-view="currentView = $event" 
      :user="user" 
      :is-admin="isAdmin"
      @logout="logout"
    />
    
    <main>
      <HomeView v-if="currentView === 'home'" />
      <AboutView v-if="currentView === 'about'" />
      <ServicesView v-if="currentView === 'services'" :user="user" :is-admin="isAdmin" />
      <PortfolioView v-if="currentView === 'portfolio'" />
      <ContactsView v-if="currentView === 'contacts'" />
      <RateView v-if="currentView === 'rate'" :user="user" :is-admin="isAdmin" />
      <NotFound v-if="currentView === '404'" @change-view="currentView = $event" />


      
      <!-- Формы аутентификации -->
      <div v-if="currentView === 'login'" class="auth-container">
        <div class="auth-form">
          <h2>Вход в систему</h2>
          <form @submit.prevent="handleLogin">
            <div class="form-group">
              <label for="username">Логин:</label>
              <input type="text" id="username" v-model="loginData.username" required>
            </div>
            <div class="form-group">
              <label for="password">Пароль:</label>
              <input type="password" id="password" v-model="loginData.password" required>
            </div>
            <button type="submit" class="auth-btn">Войти</button>
            <p class="switch-form">Нет аккаунта? <a href="#" @click.prevent="currentView = 'register'">Регистрация</a></p>
          </form>
        </div>
      </div>
      
      <div v-if="currentView === 'register'" class="auth-container">
        <div class="auth-form">
          <h2>Регистрация</h2>
          <form @submit.prevent="handleRegister">
            <div class="form-group">
              <label for="reg-username">Логин:</label>
              <input type="text" id="reg-username" v-model="registerData.username" required>
            </div>
            <div class="form-group">
              <label for="reg-email">Email:</label>
              <input type="email" id="reg-email" v-model="registerData.email" required>
            </div>
            <div class="form-group">
              <label for="reg-password">Пароль:</label>
              <input type="password" id="reg-password" v-model="registerData.password" required minlength="8">
            </div>
            <button type="submit" class="auth-btn">Зарегистрироваться</button>
            <p class="switch-form">Уже есть аккаунт? <a href="#" @click.prevent="currentView = 'login'">Войти</a></p>
          </form>
        </div>
      </div>
    </main>


    
    <Footer />
    <!-- <button v-if="currentView !== 'login' && currentView !== 'register'" 
            id="toTopButton" 
            @click="scrollToTop">
      <i class="fas fa-arrow-up"></i>
    </button> -->
  </div>
</template>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Open+Sans:wght@300;400;600;700&display=swap');

.app {
  font-family: 'Open Sans', sans-serif;
  color: #34495e;
  background-color: #f8f9fa;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.auth-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 80vh;
  padding: 20px;
}

.auth-form {
  background: white;
  padding: 40px;
  border-radius: 15px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
  max-width: 500px;
  width: 100%;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  font-weight: 500;
  color: #2c3e50;
}

.form-group input {
  width: 100%;
  padding: 12px 15px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 16px;
  transition: border-color 0.3s;
}

.form-group input:focus {
  border-color: #4facfe;
  outline: none;
  box-shadow: 0 0 0 3px rgba(79, 172, 254, 0.2);
}

.auth-btn {
  background: linear-gradient(to right, #4facfe, #00f2fe);
  color: white;
  border: none;
  padding: 12px 25px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 16px;
  font-weight: 600;
  width: 100%;
  transition: all 0.3s;
}

.auth-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.switch-form {
  text-align: center;
  margin-top: 15px;
  color: #666;
}

.switch-form a {
  color: #4facfe;
  text-decoration: none;
  font-weight: 600;
}

.switch-form a:hover {
  text-decoration: underline;
}

#toTopButton {
  position: fixed;
  bottom: 30px;
  right: 30px;
  padding: 15px;
  background: linear-gradient(to right, #4facfe, #00f2fe);
  color: white;
  border: none;
  border-radius: 50%;
  cursor: pointer;
  z-index: 999;
  width: 50px;
  height: 50px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
  transition: all 0.3s ease;
}

#toTopButton:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.3);
}

@media (max-width: 768px) {
  #toTopButton {
    bottom: 20px;
    right: 20px;
    width: 45px;
    height: 45px;
  }
}
</style>
