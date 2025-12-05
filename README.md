# 🌐 Биржа Услуг — Django + Vue

Платформа для поиска и заказа услуг. Исполнители публикуют предложения, клиенты — выбирают и заказывают.

---

## ⚙️ Технологии

- **Backend**: Python 3.10+, Django 4.2+, DRF
- **Frontend**: Vue 3 (Vite), Vue Router
- **БД**: PostgreSQL / SQLite
- **Сборка**: Docker (опционально)
- **API**: RESTful, JWT авторизация (рекомендуется)

---

## 🚀 Как запустить

### 🔧 Локально (без Docker)

#### 1. Запуск бэкенда:
```bash
cd API
python -m venv venv
source venv/bin/activate  # Linux/Mac | venv\Scripts\activate.bat (Windows)
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8000
```

### Запуск фронта
```bash
cd ../front
npm install
npm run dev
```

### Запуск через Docker
```bash
docker-compose up --build
```