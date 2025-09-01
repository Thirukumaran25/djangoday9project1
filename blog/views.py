from django.shortcuts import render
from .models import Post,Category
from django.core.paginator import Paginator
from django.db.models import Q

# Create your views here.

def post_list(request):
    posts = Post.objects.all().order_by('-published_date')
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')

    if category_id:
        posts = posts.filter(category_id=category_id)

    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))

    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    return render(request, 'post_list.html', {
        'page_obj': page_obj,
        'q': query,
        'selected_category': category_id,
        'categories': categories
    })