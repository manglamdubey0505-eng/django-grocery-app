from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Product, Category


def product_list(request):
    category_id = request.GET.get('category')

    products = Product.objects.filter(is_available=True).order_by('name')

    if category_id:
        products = products.filter(category_id=category_id)

    paginator = Paginator(products, 8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    context = {
        'products': page_obj,
        'categories': categories,
    }

    return render(request, 'products/home.html', context)
