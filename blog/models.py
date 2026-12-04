from django.db import models
from django.utils.text import slugify
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=200, unique=True, verbose_name="Название категории")
    slug = models.SlugField(unique=True, blank=True, verbose_name="URL-путь")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

class Post(models.Model):
    title = models.CharField(max_length=250, verbose_name="Заголовок")
    slug = models.SlugField(unique=True, blank=True, verbose_name="URL-путь")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='posts', verbose_name="Категория")
    author = models.CharField(max_length=100, default="Александра Коннова", verbose_name="Автор")
    content = models.TextField(verbose_name="Текст поста")
    image = models.ImageField(upload_to='blog_posts/', blank=True, null=True, verbose_name="Изображение")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    is_published = models.BooleanField(default=True, verbose_name="Опубликовано")

    class Meta:
        ordering = ['-created_at']  # Новые посты сверху
        verbose_name = "Пост"
        verbose_name_plural = "Посты"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        # Генерирует ссылку на пост автоматически
        return reverse('post_detail', kwargs={'slug': self.slug})