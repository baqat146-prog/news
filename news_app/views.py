from django.shortcuts import render
from .models import Post, Category, Advertisement


def new_page(request):
    categories = Category.objects.all()
    posts = Post.objects.all()

    # Получаем активную рекламу по позициям
    ads = Advertisement.objects.filter(is_active=True)
    ads_top = ads.filter(position='top').order_by('-priority').first()
    ads_sidebar_top = ads.filter(position='sidebar_top').order_by('-priority').first()
    ads_sidebar_bottom = ads.filter(position='sidebar_bottom').order_by('-priority').first()
    ads_infeed = ads.filter(position='infeed').order_by('-priority').first()
    ads_modal = ads.filter(position='modal').order_by('-priority').first()

    context = {
        'categories': categories,
        'posts': posts,
        'ads_top': ads_top,
        'ads_sidebar_top': ads_sidebar_top,
        'ads_sidebar_bottom': ads_sidebar_bottom,
        'ads_infeed': ads_infeed,
        'ads_modal': ads_modal,
    }
    return render(request, 'news.html', context)