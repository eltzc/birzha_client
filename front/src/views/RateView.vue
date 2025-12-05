<script setup>
import { ref, computed, onMounted, inject, watch } from 'vue'
import { Chart } from 'chart.js/auto'

const props = defineProps({
  user: Object,
  isAdmin: Boolean
})

const api = inject('api')

/**
 * Данные
 */
const services = ref([])                 // услуги
const reviewsByService = ref({})         // { serviceId: [reviews...] }
const myReviewByService = ref({})        // { serviceId: review | null }
const loading = ref(true)
const error = ref(null)
const chartInstance = ref(null)

const reportTable = ref('services')
const selectedFields = ref([])

/**
 * Форма отзыва на услугу
 * Один отзыв на услугу от пользователя (бэкенд уже обеспечивает уникальность)
 */
const reviewForm = ref({
  serviceId: null,
  rating: 5,
  text: ''
})

/**
 * Поля для отчёта
 */
const availableFields = computed(() => {
  const fieldsMap = {
    services: ['id', 'title', 'price', 'created_at', 'provider__username', 'category__name'],
    orders: ['id', 'status', 'created_at', 'customer__username', 'service__title'],
    reviews: ['id', 'rating', 'text', 'created_at', 'user__username', 'service__title']
  }
  return fieldsMap[reportTable.value] || []
})

/**
 * Загрузка услуг
 */
const loadServices = async () => {
  try {
    const res = await api.get('/services/', { params: { ordering: '-created_at' } })
    services.value = res.data.results || res.data
  } catch (err) {
    error.value = 'Ошибка загрузки услуг'
    console.error(err)
  }
}

/**
 * Загрузка отзывов по всем услугам
 */
const loadReviewsForServices = async () => {
  reviewsByService.value = {}
  myReviewByService.value = {}
  try {
    const promises = services.value.map(svc =>
      api.get('/reviews/', {
        params: { service: svc.id, ordering: '-created_at' }
      }).then(r => ({ id: svc.id, data: r.data.results || r.data }))
    )
    const results = await Promise.all(promises)
    results.forEach(({ id, data }) => {
      reviewsByService.value[id] = data
      // найдём мой отзыв, если авторизован
      if (props.user) {
        const mine = data.find(rv => rv.user?.id === props.user.id)
        myReviewByService.value[id] = mine || null
      }
    })
  } catch (err) {
    console.error('Ошибка загрузки отзывов:', err)
  }
}

/**
 * Средний рейтинг услуги
 */
const avgRating = (serviceId) => {
  const list = reviewsByService.value[serviceId] || []
  if (!list.length) return null
  const sum = list.reduce((acc, r) => acc + (r.rating || 0), 0)
  return Math.round((sum / list.length) * 10) / 10
}

/**
 * Публикация отзыва
 */
const submitReview = async () => {
  if (!props.user) {
    alert('Нужно войти в аккаунт, чтобы оставить отзыв.')
    return
  }
  if (!reviewForm.value.serviceId || !reviewForm.value.rating) {
    alert('Выберите услугу и оценку.')
    return
  }

  try {
    // Создаём новый отзыв (уникальность на бэке: один отзыв на услугу от пользователя)
    await api.post('/reviews/', {
        service: reviewForm.value.serviceId,
        rating: reviewForm.value.rating,
        text: reviewForm.value.text || '',
        user_id: props.user.id   // ← добавляем
      })

    // Сброс формы и перезагрузка отзывов для этой услуги
    const sid = reviewForm.value.serviceId
    reviewForm.value = { serviceId: null, rating: 5, text: '' }
    await reloadServiceReviews(sid)
    alert('Спасибо! Ваш отзыв сохранён.')
  } catch (err) {
    // Возможная ошибка уникального ограничения
    const msg = err.response?.data?.non_field_errors?.join?.(', ')
      || err.response?.data?.detail
      || JSON.stringify(err.response?.data)
      || 'Не удалось сохранить отзыв'
    alert(msg)
    console.error(err)
  }
}

/**
 * Перезагрузка отзывов для одной услуги
 */
const reloadServiceReviews = async (serviceId) => {
  try {
    const r = await api.get('/reviews/', { params: { service: serviceId, ordering: '-created_at' } })
    const data = r.data.results || r.data
    reviewsByService.value[serviceId] = data
    if (props.user) {
      const mine = data.find(rv => rv.user?.id === props.user.id)
      myReviewByService.value[serviceId] = mine || null
    }
    updateChart() // обновим график после новых отзывов
  } catch (err) {
    console.error('Ошибка обновления отзывов:', err)
  }
}

/**
 * Построение графика: средний рейтинг по месяцам за последние 6 месяцев по всем услугам
 */
const updateChart = () => {
  const ctx = document.getElementById('satisfactionChart')
  if (!ctx) return
  if (chartInstance.value) chartInstance.value.destroy()

  // Собираем все отзывы
  const allReviews = Object.values(reviewsByService.value).flat()

  // Группируем по месяцам (YYYY-MM) и считаем среднее
  const byMonth = {}
  allReviews.forEach(rv => {
    const dt = rv.created_at ? new Date(rv.created_at) : null
    if (!dt || isNaN(dt)) return
    const key = `${dt.getFullYear()}-${String(dt.getMonth() + 1).padStart(2, '0')}`
    byMonth[key] = byMonth[key] || { sum: 0, count: 0 }
    byMonth[key].sum += rv.rating || 0
    byMonth[key].count += 1
  })

  // Последние 6 месяцев метки
  const now = new Date()
  const labels = []
  for (let i = 5; i >= 0; i--) {
    const d = new Date(now.getFullYear(), now.getMonth() - i, 1)
    const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}`
    labels.push(key)
  }

  const data = labels.map(key => {
    const item = byMonth[key]
    if (!item || item.count === 0) return 0
    return Math.round((item.sum / item.count) * 10) / 10
  })

  chartInstance.value = new Chart(ctx, {
    type: 'line',
    data: {
      labels: labels.map(k => {
        const [y, m] = k.split('-')
        return new Date(Number(y), Number(m) - 1, 1).toLocaleString('ru', { month: 'short', year: 'numeric' })
      }),
      datasets: [{
        label: 'Средний рейтинг по месяцам',
        data,
        borderColor: 'rgba(75, 192, 192, 1)',
        backgroundColor: 'rgba(75, 192, 192, 0.2)',
        borderWidth: 3,
        pointRadius: 5,
        pointBackgroundColor: '#fff',
        pointBorderWidth: 2,
        pointHoverRadius: 7,
        fill: true
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { position: 'top', labels: { usePointStyle: true, padding: 20 } }
      },
      scales: {
        y: { beginAtZero: true, max: 5, grid: { color: 'rgba(0, 0, 0, 0.1)' } },
        x: { grid: { display: false } }
      }
    }
  })
}

/**
 * Генерация отчёта
 */
const generateReport = async () => {
  if (!props.isAdmin || !selectedFields.value.length) return
  try {
    const response = await api.get('/reports/generate/', {
      params: { table: reportTable.value, fields: selectedFields.value.join(',') },
      responseType: 'blob'
    })
    const url = window.URL.createObjectURL(new Blob([response.data]))
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', `${reportTable.value}_report_${new Date().toISOString().split('T')[0]}.xlsx`)
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    selectedFields.value = []
  } catch (error) {
    console.error('Ошибка генерации отчета:', error)
    alert('Не удалось сгенерировать отчет. Проверьте выбранные поля.')
  }
}

onMounted(async () => {
  loading.value = true
  error.value = null
  try {
    await loadServices()
    await loadReviewsForServices()
    updateChart()
  } finally {
    loading.value = false
  }
})

/**
 * Обновлять график и данные при изменении списка услуг (на случай фильтрации, если добавишь)
 */
watch(services, () => {
  updateChart()
})
</script>

<template>
  <div class="rate-container">
    <h2>Оценки услуг и отзывы</h2>

    <div v-if="loading" class="loading">Загрузка...</div>
    <div v-else-if="error" class="error">{{ error }}</div>

    <div v-else class="services-reviews-grid">
      <div v-for="svc in services" :key="svc.id" class="service-card">
        <div class="service-header">
          <h3>{{ svc.title }}</h3>
          <p class="provider">Исполнитель: {{ svc.provider?.username || '—' }}</p>
        </div>
        <p class="price">Цена: {{ svc.price }} ₽</p>

        <div class="rating-summary">
          <span v-if="avgRating(svc.id) !== null">Средний рейтинг: ★ {{ avgRating(svc.id) }}</span>
          <span v-else>Отзывов пока нет</span>
          <span class="reviews-count">Всего отзывов: {{ (reviewsByService[svc.id] || []).length }}</span>
        </div>

        <ul class="reviews-list">
          <li v-for="rv in (reviewsByService[svc.id] || [])" :key="rv.id" class="review-item">
            <div class="review-row">
              <span class="stars">★ {{ rv.rating }}</span>
              <span class="author">{{ rv.user?.username || 'Аноним' }}</span>
              <span class="date">{{ new Date(rv.created_at).toLocaleString('ru') }}</span>
            </div>
            <p class="text">{{ rv.text }}</p>
          </li>
        </ul>

        <!-- Форма добавления отзыва -->
        <div v-if="user" class="review-form">
          <template v-if="myReviewByService[svc.id]">
            <div class="already-rated">
              Вы уже оставили отзыв для этой услуги. Спасибо!
            </div>
          </template>
          <template v-else>
            <label class="field">
              Оценка:
              <input type="range" min="1" max="5" v-model.number="reviewForm.rating">
              <span class="score">{{ reviewForm.rating }}</span>
            </label>
            <label class="field">
              Комментарий:
              <textarea v-model="reviewForm.text" rows="3" placeholder="Ваш комментарий (необязательно)"></textarea>
            </label>
            <button class="submit-btn"
                    @click="reviewForm.serviceId = svc.id; submitReview()">
              Оставить отзыв
            </button>
          </template>
        </div>
      </div>
    </div>

    <div id="satisfaction-chart">
      <h3>Средний рейтинг по месяцам (последние 6 месяцев)</h3>
      <div class="chart-wrap">
        <canvas id="satisfactionChart"></canvas>
      </div>
    </div>

    <!-- Админ: генерация отчёта -->
    <div v-if="isAdmin" class="admin-report-section">
      <h3>Генерация отчета</h3>
      <div class="form-group">
        <label for="report-table-select">Выберите таблицу:</label>
        <select id="report-table-select" v-model="reportTable">
          <option value="services">Услуги</option>
          <option value="orders">Заказы</option>
          <option value="reviews">Отзывы</option>
        </select>
      </div>
      <div class="form-group">
        <label>Выберите поля:</label>
        <div class="field-selection">
          <label v-for="field in availableFields" :key="field">
            <input type="checkbox" :value="field" v-model="selectedFields">
            {{ field }}
          </label>
        </div>
      </div>
      <button @click="generateReport" :disabled="!selectedFields.length" class="admin-btn">
        <i class="fas fa-file-excel"></i> Скачать отчет
      </button>
    </div>
  </div>
</template>

<style scoped>
.rate-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 3rem 20px;
}

.loading, .error {
  text-align: center;
  padding: 20px;
  font-size: 1.1rem;
}

.services-reviews-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
  gap: 20px;
}

.service-card {
  background-color: #fff;
  border: 1px solid #eee;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 5px 20px rgba(0,0,0,0.08);
}

.service-header h3 {
  margin: 0 0 6px 0;
  font-size: 1.25rem;
  color: #2c3e50;
}

.provider {
  color: #7f8c8d;
  font-style: italic;
  margin-bottom: 10px;
}

.price {
  font-weight: 600;
  color: #27ae60;
  margin-bottom: 10px;
}

.rating-summary {
  display: flex;
  gap: 12px;
  align-items: center;
  margin: 6px 0 12px;
  color: #2c3e50;
}
.rating-summary .reviews-count {
  color: #7f8c8d;
}

.reviews-list {
  list-style: none;
  padding: 0;
  margin: 0 0 12px;
  display: grid;
  gap: 8px;
}

.review-item {
  background: #f9f9f9;
  border-radius: 8px;
  padding: 10px 12px;
}

.review-row {
  display: grid;
  grid-template-columns: 70px 1fr auto;
  align-items: center;
  gap: 10px;
  font-size: 0.95rem;
  margin-bottom: 6px;
}
.review-row .stars { font-weight: 700; color: #f39c12; }
.review-row .author { color: #2c3e50; }
.review-row .date { color: #7f8c8d; font-size: 0.85rem; }

.text {
  color: #2c3e50;
  line-height: 1.5;
}

.review-form {
  border-top: 1px dashed #e0e0e0;
  padding-top: 12px;
}

.field {
  display: block;
  margin: 12px 0;
}
.field input[type="range"] {
  width: 100%;
}
.field .score {
  display: inline-block;
  width: 32px;
  text-align: center;
  font-weight: bold;
  color: #4facfe;
  margin-left: 6px;
}
.field textarea {
  width: 100%;
  min-height: 90px;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 8px;
}

.submit-btn {
  background: #27ae60;
  color: white;
  border: none;
  padding: 10px 18px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 15px;
  font-weight: 600;
  transition: all 0.3s;
  margin-top: 6px;
}
.submit-btn:hover {
  background: #219653;
  transform: translateY(-2px);
}

#satisfaction-chart {
  margin-top: 30px;
  background: white;
  padding: 18px;
  border-radius: 12px;
  box-shadow: 0 5px 20px rgba(0,0,0,0.08);
}
#satisfaction-chart h3 {
  text-align: center;
  margin-bottom: 18px;
  color: #2c3e50;
}
.chart-wrap {
  position: relative;
  width: 100%;
  height: 380px;
}
.chart-wrap canvas {
  width: 100% !important;
  height: 100% !important;
}

.admin-report-section {
  margin-top: 40px;
  padding: 25px;
  background: #f8f9fa;
  border-radius: 12px;
  border: 1px solid #e9ecef;
}

.field-selection {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  gap: 10px;
  margin-top: 10px;
}
.field-selection label {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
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
  .rate-container { padding: 2rem 15px; }
  .services-reviews-grid { grid-template-columns: 1fr; }
}
</style>
