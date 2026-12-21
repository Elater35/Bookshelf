from django.contrib import admin

from .models import Book, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'in_stock', 'stock', 'category')
    list_filter = ('category', 'author', 'stock')
    search_fields = ('title', 'author', 'description')
    list_editable = ('price', 'stock')
