from django.db import models


class Category(models.Model):
    name = models.CharField("Категория", max_length=100)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField("Заголовок", max_length=255)
    Category = models.ForeignKey("Category", on_delete=models.CASCADE, verbose_name="Категория")
    image_url = models.URLField("Фото (URL)", max_length=500, blank=True, null=True,
                                help_text="Вставьте прямую ссылку на изображение")
    content = models.TextField("Текст")
    createtime = models.DateTimeField("Дата публикации", auto_now_add=True)

    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"
        ordering = ['-createtime']

    def __str__(self):
        return self.title


class Advertisement(models.Model):
    POSITION_CHOICES = [
        ('top', 'Верхний баннер'),
        ('sidebar_top', 'Сайдбар верх'),
        ('sidebar_bottom', 'Сайдбар низ'),
        ('infeed', 'В ленте новостей'),
        ('modal', 'В модальном окне'),
    ]

    title = models.CharField("Название рекламы", max_length=200)
    image_url = models.URLField("Баннер (URL)", max_length=500, blank=True, null=True,
                                help_text="Вставьте прямую ссылку на баннер")
    link = models.URLField("Ссылка для перехода", blank=True, null=True)
    position = models.CharField("Позиция", max_length=20, choices=POSITION_CHOICES, default='top')
    is_active = models.BooleanField("Активна", default=True)
    priority = models.PositiveIntegerField("Приоритет", default=0, help_text="Чем больше, тем выше")

    class Meta:
        verbose_name = "Реклама"
        verbose_name_plural = "Рекламы"
        ordering = ['-priority', '-is_active']

    def __str__(self):
        return f"{self.title} ({self.get_position_display()})"