from django.db import models
from django.utils.text import slugify


class SlugifyMixin:
    def generate_unique_slug(self, field_value, model_cls):
        base = slugify(field_value)[:200]
        slug = base
        counter = 1
        while model_cls.objects.filter(slug=slug).exists():
            counter += 1
            slug = f"{base}-{counter}"
        return slug


class Category(models.Model, SlugifyMixin):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)

    class Meta:
        ordering = ['title']
        indexes = [models.Index(fields=['slug'])]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = self.generate_unique_slug(self.title, Category)
        super().save(*args, **kwargs)


class Post(models.Model, SlugifyMixin):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    content = models.TextField()
    author = models.CharField(max_length=100, default='anonymous')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="posts")

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = self.generate_unique_slug(self.title, Post)
        super().save(*args, **kwargs)
