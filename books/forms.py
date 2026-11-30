from django import forms

from books.models import Category


class HtmlForm(forms.Form):
    name = forms.CharField(label="Категорія", max_length=100)
    description = forms.CharField(label="Опис")

class CategoryForm(forms.ModelForm):
    name = forms.CharField(
        label="Категорія",
        max_length=50,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введіть назву'
        })
    )
    description = forms.CharField(
        label="Опис категорії",
        max_length=100,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Введіть опис'
        })
    )


    class Meta:
        model = Category
        fields = ('name', 'description')
