import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from products.models import Product, Category
from django.utils.text import slugify

# Get or create categories
electronics, _ = Category.objects.get_or_create(
    name='Electronics',
    defaults={'slug': 'electronics', 'description': 'Electronic devices and gadgets'}
)

clothing, _ = Category.objects.get_or_create(
    name='Clothing',
    defaults={'slug': 'clothing', 'description': 'Fashion and apparel'}
)

books, _ = Category.objects.get_or_create(
    name='Books',
    defaults={'slug': 'books', 'description': 'Educational and entertainment books'}
)

# Products to add
products_to_add = [
    {
        'name': 'Samsung Galaxy S24',
        'description': 'High-performance Android smartphone with excellent camera.',
        'price': 899.99,
        'category': electronics,
        'stock': 30,
        'image': 'products/samsung_galaxy_s24.png'
    },
    {
        'name': 'Sony Wireless Headphones',
        'description': 'Premium noise-cancelling wireless headphones with amazing sound quality.',
        'price': 299.99,
        'category': electronics,
        'stock': 45,
        'image': 'products/sony_wireless_headphones.png'
    },
    {
        'name': 'Blue Denim Jeans',
        'description': 'Classic blue denim jeans, comfortable and durable.',
        'price': 49.99,
        'category': clothing,
        'stock': 100,
        'image': 'products/blue_denim_jeans.png'
    },
    {
        'name': 'Python Programming Book',
        'description': 'Learn Python from basics to advanced concepts.',
        'price': 39.99,
        'category': books,
        'stock': 25,
        'image': 'products/python_programming_book.png' # Added missing comma
    }, # Added missing comma
    {
        'name': 'MacBook Pro 16"',
        'description': 'Powerful laptop for professionals and developers.',
        'price': 2499.99,
        'category': electronics,
        'stock': 15,
        'image': 'products/macbook_pro_16.png'
    },
]

# Add products
for product_data in products_to_add:
    name = product_data['name']
    
    # Check if product already exists
    if not Product.objects.filter(name=name).exists():
        Product.objects.create(
            name=name,
            slug=slugify(name),
            description=product_data['description'],
            price=product_data['price'],
            category=product_data['category'],
            stock=product_data['stock'],
            is_active=True
        )
        print(f"✓ Added: {name}")
    else:
        print(f"✓ Already exists: {name}")

print(f"\nTotal products: {Product.objects.count()}")
print("\nAll products:")
for p in Product.objects.all().values('name', 'category__name', 'price'):
    print(f"  - {p['name']} ({p['category__name']}) - ${p['price']}")
