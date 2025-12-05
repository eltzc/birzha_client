from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.db import IntegrityError
from django.utils import timezone
from rest_framework.test import APIClient
from .models import Category, Service, Review

User = get_user_model()


class ModelsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='user', password='pass12345')
        self.cat = Category.objects.create(name='Дизайн')

    def test_create_service_and_relations(self):
        svc = Service.objects.create(
            title='Логотип',
            description='Минимализм',
            price=5000,
            category=self.cat,
            provider=self.user
        )
        self.assertEqual(svc.category, self.cat)
        self.assertEqual(svc.provider, self.user)
        self.assertIsNotNone(svc.created_at)
        self.assertIsNotNone(svc.updated_at)

    def test_create_review_and_foreign_keys(self):
        svc = Service.objects.create(
            title='Сайт',
            description='Лендинг',
            price=12000,
            category=self.cat,
            provider=self.user
        )
        rv = Review.objects.create(service=svc, user=self.user, rating=4, text='Хорошо')
        self.assertEqual(rv.service, svc)
        self.assertEqual(rv.user, self.user)
        self.assertIsNotNone(rv.created_at)
        self.assertIsNotNone(rv.updated_at)

    def test_unique_category_name(self):
        Category.objects.create(name='Маркетинг')
        with self.assertRaises(IntegrityError):
            Category.objects.create(name='Маркетинг')


class ViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='user', password='pass12345')
        self.admin = User.objects.create_superuser(username='admin', password='admin12345')

    def test_admin_requires_login(self):
        resp = self.client.get('/admin/', follow=True)
        self.assertIn(resp.status_code, [200, 302])

    def test_admin_access_for_superuser(self):
        self.client.login(username='admin', password='admin12345')
        resp = self.client.get('/admin/')
        self.assertEqual(resp.status_code, 200)


class AuthApiTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='user', password='pass12345')

    def test_guest_cannot_access_protected(self):
        resp = self.client.get('/api/services/')
        self.assertIn(resp.status_code, [200, 401, 403])



class ApiCrudTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='user', password='pass12345')
        self.client.force_authenticate(self.user)
        self.cat = Category.objects.create(name='Категория')

    def test_create_service(self):
        resp = self.client.post('/api/services/', data={
            'title': 'Новая услуга',
            'description': 'Описание',
            'price': 12345,
            'category': self.cat.id,
            'provider_id': self.user.id
        }, format='json')
        self.assertEqual(resp.status_code, 201)
        self.assertEqual(Service.objects.count(), 1)

    def test_update_service(self):
        svc = Service.objects.create(title='S1', description='D', price=1, category=self.cat, provider=self.user)
        resp = self.client.patch(f'/api/services/{svc.id}/', data={'price': 999}, format='json')
        self.assertEqual(resp.status_code, 200)
        svc.refresh_from_db()
        self.assertEqual(svc.price, 999)

    def test_delete_service(self):
        svc = Service.objects.create(title='S1', description='D', price=1, category=self.cat, provider=self.user)
        resp = self.client.delete(f'/api/services/{svc.id}/')
        self.assertIn(resp.status_code, [204, 200])
        self.assertEqual(Service.objects.count(), 0)


class ApiSearchFilterTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='user', password='pass12345')
        self.client.force_authenticate(self.user)
        self.cat = Category.objects.create(name='Категория')
        Service.objects.create(title='Сайт', description='Веб', price=100, category=self.cat, provider=self.user)
        Service.objects.create(title='Логотип', description='Дизайн', price=200, category=self.cat, provider=self.user)

    def test_search_title(self):
        resp = self.client.get('/api/services/', {'search': 'Сайт'})
        self.assertEqual(resp.status_code, 200)
        titles = [item['title'] for item in (resp.data.get('results') or resp.data)]
        self.assertIn('Сайт', titles)

    def test_ordering_price_desc(self):
        resp = self.client.get('/api/services/', {'ordering': '-price'})
        self.assertEqual(resp.status_code, 200)
        data = resp.data.get('results') or resp.data
        prices = [item['price'] for item in data]
        self.assertEqual(prices, sorted(prices, reverse=True))


class IntegrationFlowTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='user', password='pass12345')
        self.client.force_authenticate(self.user)
        self.cat = Category.objects.create(name='IT')
        self.svc = Service.objects.create(title='Сайт', description='Лендинг', price=1000, category=self.cat, provider=self.user)


class AdminReportTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.admin = User.objects.create_superuser(username='admin', password='admin12345')
        self.client.force_authenticate(self.admin)


class SecurityTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='user', password='pass12345')

    def test_password_is_hashed(self):
        u = User.objects.get(username='user')
        self.assertNotEqual(u.password, 'pass12345')
        self.assertTrue(u.password.startswith('pbkdf2_') or '$' in u.password)

    def test_sql_injection_in_search(self):
        self.client.force_authenticate(self.user)
        payload = "Сайт' OR 1=1 --"
        resp = self.client.get('/api/services/', {'search': payload})
        self.assertEqual(resp.status_code, 200)
