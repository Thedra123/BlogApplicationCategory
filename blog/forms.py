from django import forms
from blog.models import Post, Category


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'author', 'category']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', "placeholder": "Enter title", "autofocus": True}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 8, "placeholder": "Write your content..."}),
            'author': forms.TextInput(attrs={'class': 'form-control', "placeholder": "Author"}),
            'category': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = "Select a category"

    def clean_title(self):
        title = (self.cleaned_data.get('title') or "").strip()
        if len(title) < 3:
            raise forms.ValidationError("Title must be at least 3 characters long.")
        return title

    def clean_content(self):
        content = (self.cleaned_data.get('content') or "").strip()
        if len(content) < 10:
            raise forms.ValidationError("Content must be at least 10 characters long.")
        return content


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['title']
        widgets = {'title': forms.TextInput(attrs={'class': 'form-control', "placeholder": "Category title"})}
