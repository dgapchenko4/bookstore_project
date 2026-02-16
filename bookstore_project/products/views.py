from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Product, Brand, Category

# 👇 ДОБАВЬТЕ ЭТУ ФУНКЦИЮ
def get_user_role(user):
    """Определение роли пользователя"""
    if not user.is_authenticated:
        return 'guest'
    if user.is_superuser:
        return 'admin'
    if user.groups.filter(name='Менеджеры').exists():
        return 'manager'
    if user.groups.filter(name='Клиенты').exists():
        return 'client'
    return 'user'

def product_list(request):
    """Список товаров"""
    # Получаем все товары
    products = Product.objects.all().select_related('brand', 'category')
    
    # Поиск
    query = request.GET.get('q')
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(brand__name__icontains=query) |
            Q(category__name__icontains=query)
        )
    
    # Сортировка
    sort = request.GET.get('sort')
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'name':
        products = products.order_by('name')
    else:
        products = products.order_by('-id')
    
    # 👇 ПАГИНАЦИЯ - создаем page_obj
    paginator = Paginator(products, 12)  # 12 товаров на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Получаем бренды для фильтра
    brands = Brand.objects.all().order_by('name')
    
    # 👇 ВАЖНО: передаем все переменные в шаблон
    context = {
        'page_obj': page_obj,                    # ← это нужно для шаблона
        'brands': brands,
        'user_role': get_user_role(request.user), # ← это нужно для шаблона
        'search_query': query,
        'current_sort': sort,
        'user': request.user,
    }
    
    return render(request, 'products/product_list.html', context)