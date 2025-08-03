from django.shortcuts import render, get_object_or_404
from django.db.models import Q # Import Q for complex queries
from django.http import HttpResponse
from django.core.paginator import Paginator
from .models import Post, Category, Tag # Import Tag model

def index(request):
    posts = Post.objects.all().order_by('-created_time')
    paginator = Paginator(posts, 5) # Show 5 posts per page.
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    categories = Category.objects.all()
    tags = Tag.objects.all()
    return render(request, 'index.html', {'page_obj': page_obj, 'categories': categories, 'tags': tags})

def post_detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    return render(request, 'detail.html', {'post': post})

def category_view(request, category_name):
    category = get_object_or_404(Category, name=category_name)
    posts = Post.objects.filter(category=category).order_by('-created_time')
    return render(request, 'category.html', {'category': category, 'posts': posts})

def tag_view(request, tag_name):
    tag = get_object_or_404(Tag, name=tag_name)
    posts = Post.objects.filter(tags=tag).order_by('-created_time')
    return render(request, 'tag.html', {'tag': tag, 'posts': posts})

def search_view(request):
    query = request.GET.get('q')
    results = []
    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        ).order_by('-created_time')
    return render(request, 'search_results.html', {'query': query, 'results': results})

def add_dummy_data(request):
    # Create categories
    cat1, _ = Category.objects.get_or_create(name='技术')
    cat2, _ = Category.objects.get_or_create(name='生活')

    # Create tags
    tag1, _ = Tag.objects.get_or_create(name='Python')
    tag2, _ = Tag.objects.get_or_create(name='Django')
    tag3, _ = Tag.objects.get_or_create(name='旅行')

    # Create posts
    post1 = Post.objects.create(
        title='Django入门',
        content='这是一篇关于Django入门的文章。',
        category=cat1
    )
    post1.tags.add(tag1, tag2)

    post2 = Post.objects.create(
        title='我的旅行日记',
        content='记录我的旅行点滴。',
        category=cat2
    )
    post2.tags.add(tag3)

    return HttpResponse("Dummy data added successfully.")
