<script setup>
import { ref, onMounted, inject } from 'vue'

const props = defineProps({
  user: Object,
  isAdmin: Boolean
})

const api = inject('api')

const services = ref([])
const categories = ref([])
const loading = ref(true)
const error = ref(null)

const searchQuery = ref('')
const selectedCategory = ref('')
const ordering = ref('-created_at') // можно 'price' или '-price'

const newService = ref({
  title: '',
  description: '',
  price: '',
  category: null
})

const loadServices = async () => {
  loading.value = true
  error.value = null
  try {
    const response = await api.get('/services/', {
      params: {
        search: searchQuery.value || undefined,
        category: selectedCategory.value || undefined,
        ordering: ordering.value || undefined
      }
    })
    services.value = response.data.results || response.data
  } catch (err) {
    error.value = 'Ошибка загрузки услуг'
    console.error(err)
  } finally {
    loading.value = false
  }
}

const loadCategories = async () => {
  try {
    const response = await api.get('/categories/')
    categories.value = response.data.results || response.data
  } catch (err) {
    console.error('Ошибка загрузки категорий:', err)
  }
}

const createService = async () => {
  if (!props.isAdmin || !props.user) return
  try {
    await api.post('/services/', {
      title: newService.value.title,
      description: newService.value.description,
      price: parseFloat(newService.value.price),
      category: parseInt(newService.value.category),
      provider_id: props.user.id // важно: в сериализаторе поле write-only — provider_id
    })
    newService.value = { title: '', description: '', price: '', category: null }
    await loadServices()
    alert('Услуга успешно добавлена!')
  } catch (err) {
    const msg = err.response?.data?.detail
      || err.response?.data?.non_field_errors?.join?.(', ')
      || 'Проверьте данные'
    alert('Ошибка создания услуги: ' + msg)
    console.error(err)
  }
}

onMounted(() => {
  loadCategories()
  loadServices()
})
</script>

<template>
  <div class="services-container">
    <section class="service-section">
      <h2>Все услуги</h2>

      <div class="filters">
        <input
          type="text"
          v-model="searchQuery"
          @input="loadServices"
          placeholder="Поиск услуг..."
        >
        <select v-model="selectedCategory" @change="loadServices">
          <option value="">Все категории</option>
          <option v-for="c in categories" :key="c.id" :value="c.id">
            {{ c.name }}
          </option>
        </select>
        <select v-model="ordering" @change="loadServices">
          <option value="-created_at">Новые сначала</option>
          <option value="created_at">Старые сначала</option>
          <option value="price">Цена по возрастанию</option>
          <option value="-price">Цена по убыванию</option>
        </select>
      </div>

      <div v-if="loading" class="loading">Загрузка...</div>
      <div v-else-if="error" class="error">{{ error }}</div>

      <div v-else class="service-grid">
        <div v-for="service in services" :key="service.id" class="service-card">
          <div class="service-icon">
            <i class="fas fa-box-open"></i>
          </div>
          <h3>{{ service.title }}</h3>
          <p>{{ service.description }}</p>
          <p class="price">Цена: {{ service.price }} ₽</p>
          <p class="provider">
            Исполнитель: {{ service.provider?.username || 'Не указан' }}
          </p>
        </div>
      </div>
    </section>

    <section v-if="isAdmin" class="admin-section">
      <h2>Добавить новую услугу</h2>
      <form @submit.prevent="createService" class="admin-form">
        <div class="form-group">
          <label for="title">Название услуги:</label>
          <input
            type="text"
            id="title"
            v-model="newService.title"
            required
            placeholder="Например: Разработка сайта"
          >
        </div>

        <div class="form-group">
          <label for="description">Описание:</label>
          <textarea
            id="description"
            v-model="newService.description"
            required
            placeholder="Подробное описание услуги"
          ></textarea>
        </div>

        <div class="form-group">
          <label for="price">Цена (в рублях):</label>
          <input
            type="number"
            id="price"
            v-model="newService.price"
            required
            min="0"
            step="0.01"
            placeholder="1000.00"
          >
        </div>

        <div class="form-group">
          <label for="category">Категория:</label>
          <select
            id="category"
            v-model="newService.category"
            required
          >
            <option value="">Выберите категорию</option>
            <option
              v-for="category in categories"
              :key="category.id"
              :value="category.id"
            >
              {{ category.name }}
            </option>
          </select>
        </div>

        <button type="submit" class="admin-btn">
          <i class="fas fa-plus"></i> Добавить услугу
        </button>
      </form>
    </section>
  </div>
</template>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600&display=swap');

.services-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 3rem 20px;
  font-family: 'Open Sans', sans-serif;
}

.filters {
  display: grid;
  grid-template-columns: 1fr 220px 220px;
  gap: 1rem;
  margin-bottom: 1rem;
}

.service-section {
  margin-bottom: 3.5rem;
  padding: 2.5rem;
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 5px 20px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
}

.service-section:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
}

.service-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 2rem;
  margin-top: 2rem;
}

.service-card {
  background: #f9f9f9;
  border-radius: 10px;
  padding: 25px;
  text-align: center;
  transition: all 0.3s ease;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.05);
}

.service-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 15px 30px rgba(0, 0, 0, 0.1);
  background: #fff;
}

.service-icon {
  width: 70px;
  height: 70px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: #e6f7ff;
  margin: 0 auto 20px;
  color: #4facfe;
  font-size: 1.5rem;
}

.service-card h3 {
  font-size: 1.4rem;
  margin-bottom: 12px;
  color: #2c3e50;
}

.service-card p {
  color: #666;
  line-height: 1.6;
}

.price {
  font-weight: bold;
  color: #27ae60;
  font-size: 1.1rem;
  margin: 8px 0;
}

.provider {
  color: #7f8c8d;
  font-style: italic;
  margin-bottom: 15px;
}

.loading, .error {
  text-align: center;
  padding: 20px;
  font-size: 1.2rem;
}

.error {
  color: #e74c3c;
}

.admin-section {
  margin-top: 40px;
  padding: 30px;
  background: #f8f9fa;
  border-radius: 12px;
  border: 1px solid #e9ecef;
}

.admin-form {
  max-width: 600px;
  margin: 0 auto;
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

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 12px 15px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 16px;
  transition: border-color 0.3s;
}

.form-group input:focus,
.form-group textarea:focus,
.form-group select:focus {
  border-color: #4facfe;
  outline: none;
  box-shadow: 0 0 0 3px rgba(79, 172, 254, 0.2);
}

.form-group textarea {
  min-height: 120px;
  resize: vertical;
}

.admin-btn {
  background: #27ae60;
  color: white;
  border: none;
  padding: 12px 25px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 16px;
  font-weight: 600;
  transition: all 0.3s;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-top: 10px;
}

.admin-btn:hover {
  background: #219653;
  transform: translateY(-2px);
}

@media (max-width: 768px) {
  .services-container {
    padding: 2rem 15px;
  }
  .service-section {
    padding: 2rem 1.5rem;
  }
  .filters {
    grid-template-columns: 1fr;
  }
}
</style>
