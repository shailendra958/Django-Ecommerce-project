from django.shortcuts import render, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from .models import Product, Category, Review


from django.db.models import Q


class ProductListView(View):
    def get(self, request):
        products = Product.objects.filter(is_active=True)
        categories = Category.objects.all()

        # Filter by category
        category_id = request.GET.get('category')
        if category_id and category_id.isdigit():
            products = products.filter(category_id=int(category_id))

        # Filter by price range
        min_price = request.GET.get('min_price')
        max_price = request.GET.get('max_price')

        # parse and apply numeric filters safely
        if min_price:
            try:
                min_price_val = float(min_price)
                products = products.filter(price__gte=min_price_val)
            except (ValueError, TypeError):
                pass

        if max_price:
            try:
                max_price_val = float(max_price)
                products = products.filter(price__lte=max_price_val)
            except (ValueError, TypeError):
                pass

        # Search across name, description, category
        search_query = request.GET.get('q', '').strip()
        if search_query:
            query_filter = (
                Q(name__icontains=search_query)
                | Q(description__icontains=search_query)
                | Q(category__name__icontains=search_query)
            )
            products = products.filter(query_filter)

        context = {
            'products': products.distinct(),
            'categories': categories,
            'search_query': search_query,
            'selected_category': category_id or '',
            'min_price': min_price or '',
            'max_price': max_price or '',
        }
        return render(request, 'products/product_list.html', context)


class ProductDetailView(View):
    def get(self, request, slug):
        product = get_object_or_404(Product, slug=slug, is_active=True)
        reviews = product.reviews.all()
        similar_products = Product.objects.filter(
            category=product.category, 
            is_active=True
        ).exclude(id=product.id)[:4]
        
        context = {
            'product': product,
            'reviews': reviews,
            'similar_products': similar_products,
        }
        return render(request, 'products/product_detail.html', context)


class CategoryDetailView(View):
    def get(self, request, slug):
        category = get_object_or_404(Category, slug=slug)
        products = category.products.filter(is_active=True)
        
        context = {
            'category': category,
            'products': products,
        }
        return render(request, 'products/category_detail.html', context)


class AddReviewView(LoginRequiredMixin, View):
    def post(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        
        review, created = Review.objects.update_or_create(
            product=product,
            author=request.user,
            defaults={'rating': rating, 'comment': comment}
        )
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'status': 'success'})
        
        return redirect(product.get_absolute_url())
