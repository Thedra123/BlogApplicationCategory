from django.contrib import messages
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

from blog.forms import PostForm, CategoryForm
from blog.models import Post, Category


def post_list(request):
    query = request.GET.get('q', '').strip()
    category_filter = request.GET.get('c', '0')

    posts = Post.objects.all()

    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))

    if category_filter != '0':
        posts = posts.filter(category__pk=category_filter)

    categories = Category.objects.all()
    paginator = Paginator(posts, 5)
    page_obj = paginator.get_page(request.GET.get('page') or 1)

    return render(request, 'blog/post_list.html', {
        'page_obj': page_obj,
        'posts': page_obj.object_list,
        'q': query,
        'categories': categories,
        'c_selected': category_filter,
    })


def post_search(request):
    return redirect('blog:post_list')


def post_create(request):
    form = PostForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            post = form.save()
            messages.success(request, f"Post '{post.title}' created successfully.")
            return redirect('blog:post_detail', slug=post.slug)
        messages.error(request, "Please correct the errors below.")
    return render(request, 'blog/post_form.html', {'form': form, "mode": "create"})


def post_detail_by_slug(request, slug: str):
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'blog/post_detail.html', {'post': post})


def post_detail_by_pk(request, pk: int):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})


def post_delete(request, pk: int):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        post.delete()
        messages.success(request, "Post deleted successfully.")
        return redirect('blog:post_list')
    return render(request, "blog/post_confirm_delete.html", {"post": post})


def category_by_pk(request, pk: int):
    category = get_object_or_404(Category, pk=pk)
    categories = Category.objects.all()
    return render(request, 'blog/category_detail.html', {'category': category, 'categories': categories})


def post_edit_by_slug(request, slug: str):
    post = get_object_or_404(Post, slug=slug)
    return _handle_post_edit(request, post)


def post_edit_by_pk(request, pk: int):
    post = get_object_or_404(Post, pk=pk)
    return _handle_post_edit(request, post)


def _handle_post_edit(request, post):
    form = PostForm(request.POST or None, instance=post)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"Post '{post.title}' updated successfully.")
        return redirect('blog:post_list')
    return render(request, 'blog/post_form.html', {'form': form, 'mode': 'edit'})


def category_create(request):
    form = CategoryForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            category = form.save()
            messages.success(request, f"Category '{category.title}' created successfully.")
            return redirect('blog:post_list')
        messages.error(request, "⚠️ Please fix the errors.")
    return render(request, 'blog/category_form.html', {'form': form, "mode": "create"})
