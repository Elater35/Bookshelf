from django.urls import reverse
from django.utils.text import slugify
from django.core.exceptions import ValidationError
from django.db import models
from unidecode import unidecode


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Назва категорії")
    description = models.TextField(null=True, blank=True, verbose_name="Опис категорії")
    slug = models.SlugField(max_length=100, unique=True, blank=True, verbose_name="URL-слаг")

    class Meta:
        verbose_name = "Категорія"
        verbose_name_plural = "Категорії"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(unidecode(self.name))
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('books:category_detail', kwargs={'pk': self.pk})


class Book(models.Model):
    title = models.CharField(max_length=100, verbose_name="Назва книги")
    author = models.CharField(max_length=100, verbose_name="Автор")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна")
    description = models.TextField(null=True, blank=True, verbose_name="Опис")
    in_stock = models.BooleanField(default=True, verbose_name="Наявність на складі")
    stock = models.IntegerField(default=0, verbose_name="Кількість на складі")

    category = models.ForeignKey('books.Category', on_delete=models.PROTECT,
                                 related_name='books', verbose_name="Категорія")

    def __str__(self) -> str:
        return self.title

    def clean(self):
        if self.price <= 0:
            raise ValidationError('Ціна має бути більшою за 0!')

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книга"
        ordering = ["title"]
