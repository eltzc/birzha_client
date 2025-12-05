import { createApp } from 'vue'
import App from './App.vue'

// Настраиваем axios один раз для всего приложения
import axios from 'axios'

const app = createApp(App)

// Глобальная настройка axios
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api'
})

api.interceptors.request.use(config => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})


app.config.globalProperties.$api = api
app.provide('api', api)

app.mount('#app')