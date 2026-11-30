from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from books.forms import HtmlForm, CategoryForm
from books.models import Category, Book

__all__ = (
    'index', 'home', 'CategoryListView', 'CategoryDetailView',
    'CategoryCreateView', 'CategoryUpdateView', 'CategoryDeleteView'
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


class CategoryCreateView(CreateView):
    model = Category
    template_name = 'books/category_create.html'
    form_class = CategoryForm
    success_url = reverse_lazy('books:category')


class CategoryUpdateView(UpdateView):
    model = Category
    template_name = 'books/category_update.html'
    form_class = CategoryForm
    success_url = reverse_lazy('books:category')


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'books/category_delete.html'
    success_url = reverse_lazy('books:category')
