from django.contrib import messages
from django.http import HttpResponse
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView,
)
from books.forms import HtmlForm, CategoryForm, BookForm
from books.models import Category, Book

__all__ = (
    'index', 'home', 'CategoryListView', 'CategoryDetailView',
    'CategoryCreateView', 'CategoryUpdateView', 'CategoryDeleteView',
    'BookListView', 'BookDetailView', 'BookCreateView', 'BookUpdateView',
    'BookDeleteView',
)

def home(request, pk=None):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()

    form = CategoryForm()
    qs = Category.objects.all()
    context = {'object_list': qs, 'form': form}
    return render(request, 'books/categories.html', context)

def index(request):
    return render(request, 'index.html')


class CategoryListView(ListView):
    model = Category
    template_name = 'books/categories.html'


class CategoryDetailView(DetailView):
    model = Category
    template_name = 'books/category_detail.html'


class CategoryCreateView(SuccessMessageMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'books/category_create.html'
    success_url = reverse_lazy('books:category')

    def get_success_message(self, cleaned_data):
        message = 'Категорію {name} успішно створено'
        return message.format(**cleaned_data)

class CategoryUpdateView(SuccessMessageMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'books/category_update.html'
    success_url = reverse_lazy('books:category')

    def get_success_message(self, cleaned_data):
        message = 'Категорію {name} успішно відредаговано'
        return message.format(**cleaned_data)


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'books/category_delete.html'
    success_url = reverse_lazy('books:category')

    def form_valid(self, form):
        # Спочатку виконуємо видалення об'єкта через super()
        response = super().form_valid(form)

        # Формуємо повідомлення, беручи ім'я безпосередньо з об'єкта
        success_message = self.get_success_message({'name': self.object.name})

        if success_message:
            messages.success(self.request, success_message)
        return response

    def get_success_message(self, cleaned_data):
        message = 'Категорія {name} успішно видалена'
        return message.format(**cleaned_data)


class BookListView(ListView):
    model = Book
    template_name = 'books/books.html'
    # paginate_by = 5  # Пагінація

    def get_queryset(self):
        qs = super().get_queryset()
        return qs.filter(in_stock=True).select_related('category')


class BookDetailView(DetailView):
    model = Book
    template_name = 'books/book_detail.html'

    def get_queryset(self):
        qs = super().get_queryset()
        return qs.filter(in_stock=True).select_related('category')


class BookUpdateView(SuccessMessageMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'books/book_update.html'
    success_url = reverse_lazy('books:book')

    # Можна вказати статичний текст:
    # success_message = "Дані успішно оновлено!"

    # Або сформувати його динамічно:
    def get_success_message(self, cleaned_data):
        message = 'Дані про книгу {name} успішно відредаговано'
        return message.format(**cleaned_data)


class BookCreateView(SuccessMessageMixin, CreateView):
    model = Book
    template_name = 'books/book_create.html'
    form_class = BookForm
    success_url = reverse_lazy('books:book')

    def get_success_message(self, cleaned_data):
        message = 'Запис про книгу {name} успішно створено'
        return message.format(**cleaned_data)


class BookDeleteView(DeleteView):
    model = Book
    template_name = 'books/book_delete.html'
    success_url = reverse_lazy('books:book')

    def form_valid(self, form):
        # Спочатку виконуємо видалення об'єкта через super()
        response = super().form_valid(form)

        # Формуємо повідомлення, беручи ім'я безпосередньо з об'єкта
        success_message = self.get_success_message({'name': self.object.title})

        if success_message:
            messages.success(self.request, success_message)
        return response

    def get_success_message(self, cleaned_data):
        message = 'Запис про книгу {name} успішно видалено'
        return message.format(**cleaned_data)
