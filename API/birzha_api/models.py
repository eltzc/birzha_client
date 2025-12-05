from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator

# Используем встроенную модель пользователя. Пароли хранятся в хэшированном виде.
User = get_user_model()


class BaseTimestampedModel(models.Model):
    """
    Абстрактная базовая модель с датой создания и обновления записи.
    Поля автоматически заполняются на уровне ORM.
    """
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Создано")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Обновлено")

    class Meta:
        abstract = True


class Category(BaseTimestampedModel):
    """Категория услуг."""
    name = models.CharField(max_length=100, unique=True, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ["name"]


class Service(BaseTimestampedModel):
    """Услуга, размещаемая провайдером (исполнителем)."""
    provider = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='services', verbose_name="Исполнитель"
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name='services', verbose_name="Категория"
    )
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
        ordering = ["-created_at"]


class Review(BaseTimestampedModel):
    """
    Отзыв к услуге от пользователя.
    Один пользователь может оставить только один отзыв на одну услугу.
    """
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='reviews', verbose_name="Пользователь"
    )
    service = models.ForeignKey(
        Service, on_delete=models.CASCADE, related_name='reviews', verbose_name="Услуга"
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)], verbose_name="Оценка (1-5)"
    )
    text = models.TextField(blank=True, verbose_name="Текст отзыва")

    def __str__(self):
        return f"Отзыв {self.user} → {self.service} (★{self.rating})"

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["user", "service"], name="uniq_review_per_user_and_service"),
        ]
        indexes = [
            models.Index(fields=["service", "-created_at"]),
        ]


class SupportMessage(BaseTimestampedModel):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    message = models.TextField()

    class Meta:
        verbose_name = "Сообщение поддержки"
        verbose_name_plural = "Сообщения поддержки"
        ordering = ["-created_at"]

