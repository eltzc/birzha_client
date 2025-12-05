<!-- src/views/ContactsView.vue -->
<template>
  <div class="contacts-container">
    <section class="contact-info">
      <h2>Наши контакты</h2>
      <div class="contact-details">
        <div class="contact-item">
          <i class="fas fa-map-marker-alt"></i>
          <p>Адрес: Россия, г. Москва, Ленина ул., д. 30</p>
        </div>
        <div class="contact-item">
          <i class="fas fa-phone"></i>
          <p>Телефон: +7(987)161-61-61</p>
        </div>
        <div class="contact-item">
          <i class="fas fa-envelope"></i>
          <p>Email: <a href="mailto:online_birzha@mail.ru">online_birzha@mail.ru</a></p>
        </div>
      </div>
    </section>

    <section class="contact-form">
      <h2>Свяжитесь с нами</h2>
      <form @submit.prevent="handleSubmit" id="b-form">
        <div class="form-group">
          <label for="name">Имя:</label>
          <input type="text" id="name" v-model="formData.name" required>
        </div>

        <div class="form-group">
          <label for="email">Email:</label>
          <input type="email" id="email" v-model="formData.email" required>
        </div>

        <div class="form-group">
          <label for="phone">Телефон:</label>
          <input type="tel" id="phone" v-model="formData.phone" placeholder="+7 (999) 999-99-99">
        </div>

        <div class="form-group">
          <label for="message">Сообщение:</label>
          <textarea id="message" v-model="formData.message" rows="5" required></textarea>
        </div>

        <button type="submit" class="submit-btn">Отправить</button>
      </form>
    </section>
  </div>
</template>

<script setup>
import { ref, inject } from 'vue'

const api = inject('api')

const formData = ref({
  name: '',
  email: '',
  phone: '',
  message: ''
})

const loading = ref(false)

const handleSubmit = async () => {
  loading.value = true
  try {
    const payload = {
      name: formData.value.name,
      email: formData.value.email,
      phone: formData.value.phone || null,
      message: formData.value.message
    }
    await api.post('/support/messages/', payload) // ← эндпоинт создадим ниже
    alert('Спасибо! Ваше сообщение отправлено.')
    formData.value = { name: '', email: '', phone: '', message: '' }
  } catch (err) {
    const msg =
      err.response?.data?.detail ||
      err.response?.data?.error ||
      'Не удалось отправить сообщение'
    alert(msg)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.contacts-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 3rem 20px;
}

.contact-info, .contact-form {
  background: #fff;
  padding: 2.5rem;
  border-radius: 12px;
  box-shadow: 0 5px 20px rgba(0, 0, 0, 0.08);
  margin-bottom: 30px;
  transition: all 0.3s ease;
}

.contact-info:hover, .contact-form:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
}

.contact-form {
  padding: 30px;
  max-width: auto;
  margin: 0 auto;
}

.contact-details {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-top: 1.5rem;
}

#b-form {
  display: flex;
  justify-content: center;
  padding: 30px;
  flex-grow: 1;
  flex-direction: column;
}

.contact-item {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
}

.contact-item i {
  color: #4facfe;
  font-size: 1.3rem;
  min-width: 25px;
}

.contact-item p {
  line-height: 1.6;
}

.form-group {
  margin-bottom: 20px;
}

label {
  display: block;
  margin-bottom: 8px;
  font-weight: 600;
  color: #2c3e50;
}

input, textarea {
  width: 100%;
  padding: 12px 15px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-family: 'Arial', sans-serif;
  transition: all 0.3s ease;
  background: #f9f9f9;
}

input:focus, textarea:focus {
  border-color: #4facfe;
  outline: none;
  box-shadow: 0 0 0 3px rgba(79, 172, 254, 0.2);
}

.submit-btn {
  background: linear-gradient(to right, #4facfe, #00f2fe);
  color: white;
  border: none;
  padding: 14px 25px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 16px;
  font-weight: 600;
  transition: all 0.3s ease;
  width: 100%;
  letter-spacing: 0.5px;
}

.submit-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
  background: linear-gradient(to right, #3d9bf3, #00e0f1);
}

@media (max-width: 768px) {
  .contact-details {
    grid-template-columns: 1fr;
  }
  
  .contact-info, .contact-form {
    padding: 2rem 1.5rem;
  }
}
</style>