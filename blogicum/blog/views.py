from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Post, Category


def index(request):
    template = 'blog/index.html'
    post_list = Post.objects.filter(pub_date__lt=timezone.now(),
                                    is_published=True,
                                    category__is_published=True
                                    )[0:5]
    context = {'post_list': post_list}
    return render(request, template, context)


def post_detail(request, post_id):
    post = get_object_or_404(Post.objects.filter(pub_date__lt=timezone.now(),
                                                 is_published=True,
                                                 category__is_published=True,
                                                 ), id=post_id)
    context = {'post': post}
    template = 'blog/detail.html'
    return render(request, template, context)


def category_posts(request, category_slug):
    template = 'blog/category.html'
    category_post = get_object_or_404(
        Category.objects.filter(is_published=True), slug=category_slug
    )
    post_list = Post.objects.filter(category__slug=category_slug,
                                    pub_date__lt=timezone.now(),
                                    is_published=True,
                                    )
    context = {'category': category_post, 'post_list': post_list}
    return render(request, template, context)
