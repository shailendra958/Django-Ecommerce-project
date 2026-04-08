# ShopKart - Django E-Commerce Application

A fully functional e-commerce store built with Django, demonstrating core Django concepts through 6 progressive tasks.

## Project Overview

ShopKart is an educational Django project that teaches key concepts:

- **Task 1**: Models & ORM - Product and Category models with database relationships
- **Task 2**: Views & URLs - CBV and FBV patterns for product listing and detail pages
- **Task 3**: Templates - Template inheritance, custom tags, and reusable components
- **Task 4**: Authentication - User registration, login/logout with UserProfile signals
- **Task 5**: Forms & Validation - Cart management and checkout with form validation
- **Task 6**: Admin Panel - Customized admin interface with bulk actions and inline editing

## Features

✅ Product catalog with categories and pagination (12 items per page)
✅ Search functionality for products
✅ User registration with email validation
✅ Shopping cart with add/update/remove operations
✅ Checkout process with address validation and phone validation (10-digit format)
✅ Order management and confirmation pages
✅ User profiles with address and phone storage
✅ Admin panel with custom actions (Mark as shipped)
✅ Order items displayed as inline admin editing
✅ Custom template tags (top_products, cart_count, cart_total)
✅ Responsive Bootstrap UI

## Installation & Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd shopify_clone
```

### 2. Create Virtual Environment (Windows)
```bash
python -m venv env
env\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Load Sample Data
```bash
python manage.py loaddata fixtures/sample_products.json
```

### 6. Create Superuser for Admin
```bash
python manage.py createsuperuser
```

### 7. Run Development Server
```bash
python manage.py runserver
```

Visit `http://localhost:8000/` to view the store!
Visit `http://localhost:8000/admin/` to manage products and orders.

## File Structure

```
shopify_clone/
├── manage.py                      # Django management script
├── requirements.txt               # Project dependencies
├── README.md                      # This file
├── db.sqlite3                     # SQLite database
├── shopify_clone/                 # Project configuration
│   ├── settings.py               # Django settings
│   ├── urls.py                   # Main URL config
│   ├── asgi.py
│   └── wsgi.py
├── store/                        # Main Django app
│   ├── models.py                 # Database models
│   ├── views.py                  # Views (CBV & FBV)
│   ├── forms.py                  # Forms with validation
│   ├── admin.py                  # Admin customization
│   ├── urls.py                   # App URL patterns
│   ├── signals.py                # Signal handlers (UserProfile auto-create)
│   ├── validators.py             # Custom validators
│   ├── templatetags/
│   │   └── store_tags.py        # Custom template tags
│   └── migrations/
├── templates/                    # HTML templates
│   ├── base.html                # Base template with blocks
│   ├── includes/
│   │   ├── navbar.html
│   │   └── footer.html
│   └── store/
│       ├── product_list.html
│       ├── product_detail.html
│       ├── category_detail.html
│       ├── product_card.html    # Reusable component
│       ├── cart.html
│       ├── checkout.html
│       ├── order_confirmation.html
│       ├── register.html
│       ├── login.html
│       └── profile.html
├── static/                       # Static files (CSS, JS)
│   ├── css/
│   └── js/
└── fixtures/
    └── sample_products.json     # Sample data

```

## Models

### Category
- `name`: Product category name
- `slug`: URL-friendly slug (auto-generated)
- `parent`: Self-referential FK for sub-categories

### Product
- `name`, `slug`, `description`, `price`
- `category`: FK to Category
- `stock`: Available inventory
- `image`: Product image
- `is_active`: Visibility toggle
- `sales_count`: Track popular products (used in top_products tag)

### CartItem
- Links User to Product with quantity
- Unique constraint on (user, product)
- `get_total()` method for price calculation

### Order
- `order_id`: Unique order identifier
- `user`: FK to User
- `total_price`, `status`, `created_at`
- Status choices: pending, processing, shipped, delivered, cancelled

### OrderItem
- Links Order to Product
- Stores quantity and price at time of order
- Products can be deleted without losing order history (SET_NULL)

### UserProfile
- Auto-created via signal when User is created
- Stores address and phone information

## URL Patterns

| URL | View | Purpose |
|-----|------|---------|
| `/` | ProductListView | Product listing with pagination |
| `/product/<slug>/` | ProductDetailView | Product details |
| `/category/<slug>/` | CategoryDetailView | Products in category |
| `/search/` | ProductSearchView | Search products by name |
| `/register/` | register_view | User registration |
| `/login/` | LoginView | User login |
| `/logout/` | LogoutView | User logout |
| `/profile/` | UserProfileUpdateView | Update user profile |
| `/cart/` | cart_view | View shopping cart |
| `/cart/add/<id>/` | add_to_cart | Add product to cart |
| `/cart/remove/<id>/` | remove_from_cart | Remove from cart |
| `/cart/update/<id>/` | update_cart | Update quantity |
| `/checkout/` | checkout_view | Order checkout |
| `/order/<id>/confirmation/` | order_confirmation_view | Order confirmation |

## Key Concepts Covered

### Task 1: Models & ORM
- Model definition with various field types
- Slug field with auto-population via `save()`
- Foreign keys and self-referential relationships
- Meta class ordering and verbose naming
- Django ORM queries: `.filter()`, `.exclude()`, `.order_by()`, `.get()`

### Task 2: Views & URLs
- Class-Based Views (ListView, DetailView, UpdateView)
- Function-Based Views
- Named URL patterns
- get_queryset() for custom filtering
- get_context_data() for extra context
- Template parameter passing

### Task 3: Templates
- Template inheritance with `{% extends %}`
- Block tags for customizable sections
- Template filters (`|floatformat:2`, `|add:"10"`)
- Custom template tags (`@register.simple_tag`, `@register.inclusion_tag`)
- Reusable components with `{% include %}`
- Pagination template

### Task 4: Authentication
- Custom UserCreationForm extending Django's form
- Login/logout views
- @login_required decorator
- LoginRequiredMixin for CBV
- Signal handlers (post_save) for automatic UserProfile creation

### Task 5: Forms & Validation
- ModelForm creation (AddToCartForm, CheckoutForm)
- Custom clean_<field>() validation methods
- Phone number format validation using regex
- Form error handling and display
- Transaction.atomic() for database consistency

### Task 6: Admin Panel
- @admin.register decorator
- list_display for column customization
- list_filter, search_fields, date_hierarchy
- Inline admin editing (TabularInline)
- Custom admin actions with perform function
- Permission checks: has_delete_permission()
- readonly_fields for immutable data
- Fieldsets for organized form display

## Validation Examples

### Phone Number Validation
```python
def clean_phone(self):
    phone = self.cleaned_data.get('phone')
    cleaned_phone = re.sub(r'[\s\-\(\)]', '', phone)
    if not re.match(r'^\d{10}$', cleaned_phone):
        raise forms.ValidationError('Phone number must be 10 digits.')
    return phone
```

### Stock Validation
```python
if quantity > product.stock:
    messages.error(request, f'Only {product.stock} items available.')
    return redirect('product_detail', slug=product.slug)
```

## Database Queries (ORM Examples)

```python
# Filter products by price
Product.objects.filter(price__lt=500).order_by('-created_at')

# Get top 5 products by sales
Product.objects.order_by('-sales_count')[:5]

# Filter active products in category
Product.objects.filter(category__slug='electronics', is_active=True)

# Exclude out of stock
Product.objects.exclude(stock=0)

# Count products
Product.objects.filter(is_active=True).count()

# Get user's cart
CartItem.objects.filter(user=request.user)
```

## Testing the Project

### 1. Create a test user
Visit `/register/` and create an account

### 2. Add products to cart
Visit product pages and add items to cart

### 3. Checkout
Go to cart and proceed to checkout with valid phone (10 digits)

### 4. Check admin
Visit `/admin/` with superuser to see orders and bulk actions

### 5. Test search
Use search bar to find products by name

## Admin Features

- **List Display**: View orders with order_id, user, total_price, status, created_at
- **List Filter**: Filter by status and date
- **Custom Action**: "Mark as shipped" bulk action
- **Inline Editing**: Edit OrderItems directly from Order form
- **Readonly Fields**: order_id, total_price cannot be edited
- **Delete Permission**: Only superusers can delete orders

## Troubleshooting

### Migration errors
```bash
python manage.py makemigrations
python manage.py migrate
```

### Static files not loading
```bash
python manage.py collectstatic
```

### Database reset
```bash
rm db.sqlite3
python manage.py migrate
python manage.py loaddata fixtures/sample_products.json
```

## Deployment Notes

For production:
- Set `DEBUG = False` in settings.py
- Generate a secure `SECRET_KEY`
- Set `ALLOWED_HOSTS` properly
- Use PostgreSQL instead of SQLite
- Enable HTTPS
- Configure static file serving with WhiteNoise or CloudFront

## License

This project is for educational purposes.

## Contributing

This is an educational project. Feel free to fork and modify for learning purposes.

---

**Built for learning Django concepts through practical implementation.**
