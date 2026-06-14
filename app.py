"""
Single-file Django Application
Run with: python app.py
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

# Django setup
os.environ.setdefault('DJANGO_SETTINGS_MODULE', '__main__')

# Build paths
BASE_DIR = Path(__file__).resolve().parent

# Configure Django settings inline
from django.conf import settings
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='django-insecure-dev-key-only',
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=['*'],
        INSTALLED_APPS=[
            'django.contrib.contenttypes',
            'django.contrib.staticfiles',
            'corsheaders',
            'rest_framework',
        ],
        MIDDLEWARE=[
            'django.middleware.security.SecurityMiddleware',
            'corsheaders.middleware.CorsMiddleware',
            'django.contrib.sessions.middleware.SessionMiddleware',
            'django.middleware.common.CommonMiddleware',
            'django.middleware.clickjacking.XFrameOptionsMiddleware',
        ],
        DATABASES={
            'default': {
                'ENGINE': 'django.db.backends.dummy'
            }
        },
        REST_FRAMEWORK={
            'UNAUTHENTICATED_USER': None,
            'UNAUTHENTICATED_TOKEN': None,
        },
        STATIC_URL='/static/',
        STATIC_ROOT=BASE_DIR / 'staticfiles',
        CORS_ALLOW_ALL_ORIGINS=True,
        BASE_DIR=BASE_DIR,
    )

    import django
    django.setup()

# Now import Django components
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.urls import path
from django.core.management import execute_from_command_line
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.views.static import serve
from django.views.generic import RedirectView

# ============= DATA FILE PATHS =============
DATA_DIR = BASE_DIR / 'data'
USERS_FILE = DATA_DIR / 'users.json'
BOOKINGS_FILE = DATA_DIR / 'bookings.json'
SELL_FILE = DATA_DIR / 'sell-items.json'
PRODUCTS_FILE = DATA_DIR / 'products.json'


# ============= HELPER FUNCTIONS =============
def read_json(file_path):
    """Read JSON file and return data"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            if not content.strip():
                return []
            return json.loads(content)
    except FileNotFoundError:
        write_json(file_path, [])
        return []
    except json.JSONDecodeError as e:
        print(f"Error reading {file_path}: {e}")
        return []


def write_json(file_path, data):
    """Write data to JSON file"""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.flush()
        os.fsync(f.fileno())


# ============= API VIEWS =============
@csrf_exempt
@api_view(['POST'])
def register(request):
    """Register a new user"""
    data = request.data
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    confirm_password = data.get('confirm_password')

    if not all([name, email, password]):
        return Response({'ok': False, 'error': 'Missing fields'}, status=status.HTTP_400_BAD_REQUEST)

    if password != confirm_password:
        return Response({'ok': False, 'error': 'Passwords do not match'}, status=status.HTTP_400_BAD_REQUEST)

    users = read_json(USERS_FILE)
    
    if any(u['email'] == email for u in users):
        return Response({'ok': False, 'error': 'Email already registered'}, status=status.HTTP_400_BAD_REQUEST)

    new_user = {
        'id': int(datetime.now().timestamp() * 1000),
        'name': name,
        'email': email,
        'password': password
    }
    users.append(new_user)
    write_json(USERS_FILE, users)

    return Response({'ok': True}, status=status.HTTP_201_CREATED)


@csrf_exempt
@api_view(['POST'])
def login(request):
    """Login a user"""
    data = request.data
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return Response({'ok': False, 'error': 'Missing credentials'}, status=status.HTTP_400_BAD_REQUEST)

    users = read_json(USERS_FILE)
    print(f"\n=== LOGIN DEBUG ===")
    print(f"File: {USERS_FILE}")
    print(f"Total users loaded: {len(users)}")
    print(f"Login attempt - Email: '{email}', Password: '{password}'")
    
    user = next((u for u in users if u['email'] == email), None)
    
    if not user:
        print(f"LOGIN FAILED - User not found with email: {email}")
        print(f"==================\n")
        return Response({'ok': False, 'error': 'User not found. Please register first.'}, status=status.HTTP_404_NOT_FOUND)
    
    if user['password'] != password:
        print(f"LOGIN FAILED - Wrong password for user: {email}")
        print(f"==================\n")
        return Response({'ok': False, 'error': 'Wrong password. Please try again.'}, status=status.HTTP_401_UNAUTHORIZED)
    
    print(f"LOGIN SUCCESS - User: {user['name']}")
    print(f"==================\n")
    return Response({
        'ok': True,
        'user': {
            'id': user['id'],
            'name': user['name'],
            'email': user['email']
        }
    })


@api_view(['POST'])
@csrf_exempt
def book(request):
    print("[DEBUG] /api/book/ called")
    print("Headers:", dict(request.headers))
    print("Data:", request.data)
    required_fields = ['customerName', 'customerEmail', 'address', 'fromDate', 'toDate']
    if not all(request.data.get(field) for field in required_fields):
        print("[DEBUG] Missing booking fields")
        return Response({'ok': False, 'error': 'Missing booking fields'}, status=status.HTTP_400_BAD_REQUEST)

    data = request.data  # FIX: get POSTed JSON data
    bookings = read_json(BOOKINGS_FILE)
    
    booking = {
        'id': int(datetime.now().timestamp() * 1000),
        'outfitName': data.get('outfitName', ''),
        'price': data.get('price', 0),
        'img': data.get('img', ''),
        'customerName': data.get('customerName'),
        'customerEmail': data.get('customerEmail'),
        'address': data.get('address'),
        'fromDate': data.get('fromDate'),
        'toDate': data.get('toDate'),
        'totalPrice': data.get('totalPrice', 0)
    }
    bookings.append(booking)
    write_json(BOOKINGS_FILE, bookings)

    return Response({'ok': True, 'bookingId': booking['id']}, status=status.HTTP_201_CREATED)


@csrf_exempt
@api_view(['POST'])
def sell(request):
    """Create a new sell item"""
    data = request.data
    
    if not all([data.get('sellerName'), data.get('sellerEmail'), data.get('itemName'), 
                data.get('category'), data.get('askingPrice')]):
        return Response({'ok': False, 'error': 'Missing required fields'}, status=status.HTTP_400_BAD_REQUEST)

    def get_default_image(category):
        images = {
            'men-traditional': 'https://images.unsplash.com/photo-1617127365659-c47fa864d8bc?w=400&auto=format&fit=crop&q=60',
            'men-western': 'https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=400&auto=format&fit=crop&q=60',
            'women-traditional': 'https://images.unsplash.com/photo-1610189352394-e4e5e3c1c1e4?w=400&auto=format&fit=crop&q=60',
            'women-western': 'https://images.unsplash.com/photo-1518611012118-696072aa579a?w=400&auto=format&fit=crop&q=60',
            'couple': 'https://images.unsplash.com/photo-1519741497674-611481863552?w=400&auto=format&fit=crop&q=60'
        }
        return images.get(category, images['men-traditional'])

    sell_items = read_json(SELL_FILE)
    
    sell_item = {
        'id': int(datetime.now().timestamp() * 1000),
        'sellerName': data.get('sellerName'),
        'sellerEmail': data.get('sellerEmail'),
        'sellerPhone': data.get('sellerPhone', ''),
        'category': data.get('category'),
        'itemName': data.get('itemName'),
        'brand': data.get('brand', ''),
        'description': data.get('description', ''),
        'size': data.get('size', ''),
        'condition': data.get('condition', 'good'),
        'originalPrice': data.get('originalPrice', 0),
        'askingPrice': data.get('askingPrice'),
        'pickupAddress': data.get('pickupAddress', ''),
        'img': data.get('img') or get_default_image(data.get('category')),
        'status': 'approved',
        'submittedAt': datetime.now().isoformat()
    }
    sell_items.append(sell_item)
    write_json(SELL_FILE, sell_items)

    return Response({'ok': True, 'itemId': sell_item['id']}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def sell_items(request):
    """Get all sell items"""
    items = read_json(SELL_FILE)
    return Response(items)


@csrf_exempt
@api_view(['DELETE'])
def delete_sell_item(request, item_id):
    """Delete a sell item"""
    email = request.GET.get('email')
    
    items = read_json(SELL_FILE)
    item = next((i for i in items if i['id'] == int(item_id)), None)
    
    if not item:
        return Response({'ok': False, 'error': 'Item not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if item['sellerEmail'] != email:
        return Response({'ok': False, 'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
    
    items = [i for i in items if i['id'] != int(item_id)]
    write_json(SELL_FILE, items)
    return Response({'ok': True})


@csrf_exempt
@api_view(['PATCH'])
def approve_sell_item(request, item_id):
    """Approve a sell item"""
    items = read_json(SELL_FILE)
    item = next((i for i in items if i['id'] == int(item_id)), None)
    
    if not item:
        return Response({'ok': False, 'error': 'Item not found'}, status=status.HTTP_404_NOT_FOUND)
    
    item['status'] = 'approved'
    write_json(SELL_FILE, items)
    return Response({'ok': True})


@api_view(['GET'])
def products(request):
    """Get all products with optional filtering"""
    products_list = read_json(PRODUCTS_FILE)
    
    sell_items = read_json(SELL_FILE)
    approved_items = [i for i in sell_items if i.get('status') == 'approved']
    
    def get_category_gender(category):
        if 'men' in category:
            return 'men'
        if 'women' in category:
            return 'women'
        if 'couple' in category:
            return 'couple'
        return 'men'
    
    for item in approved_items:
        products_list.append({
            'id': item['id'],
            'name': item['itemName'],
            'price': item['askingPrice'],
            'img': item['img'],
            'gender': get_category_gender(item['category']),
            'category': item['category'].split('-')[-1] if '-' in item['category'] else item['category'],
            'style': 'traditional',
            'color': 'multicolor',
            'occasions': ['festive', 'party', 'casual'],
            'isUserSelling': True,
            'sellerName': item['sellerName'],
            'condition': item['condition'],
            'size': item['size']
        })
    
    gender = request.GET.get('gender')
    occasion = request.GET.get('occasion')
    style_param = request.GET.get('style')
    color = request.GET.get('color')
    min_price = request.GET.get('minPrice')
    max_price = request.GET.get('maxPrice')
    
    if gender and gender != 'any':
        products_list = [p for p in products_list if p.get('gender') == gender]
    
    if occasion and occasion != 'any':
        products_list = [p for p in products_list 
                        if occasion.lower() in [o.lower() for o in p.get('occasions', [])]]
    
    if style_param and style_param != 'any':
        products_list = [p for p in products_list 
                        if style_param.lower() in p.get('style', '').lower()]
    
    if color and color != 'any':
        products_list = [p for p in products_list 
                        if color.lower() in p.get('color', '').lower() or p.get('color') == 'multicolor']
    
    if min_price:
        products_list = [p for p in products_list if p.get('price', 0) >= float(min_price)]
    
    if max_price:
        products_list = [p for p in products_list if p.get('price', 0) <= float(max_price)]
    
    return Response(products_list)


@api_view(['GET'])
def bookings_list(request):
    """Get all bookings"""
    all_bookings = read_json(BOOKINGS_FILE)
    return Response(all_bookings)


@api_view(['GET'])
def bookings_by_email(request, email):
    """Get bookings by customer email"""
    all_bookings = read_json(BOOKINGS_FILE)
    user_bookings = [b for b in all_bookings if b.get('customerEmail') == email]
    return Response(user_bookings)


@api_view(['GET'])
def users_list(request):
    """Get all users (without passwords)"""
    all_users = read_json(USERS_FILE)
    users_safe = [{'id': u['id'], 'name': u['name'], 'email': u['email']} for u in all_users]
    return Response(users_safe)


@api_view(['GET'])
def test_data(request):
    """Test endpoint to check data loading"""
    return Response({
        'users_file_path': str(USERS_FILE),
        'file_exists': os.path.exists(USERS_FILE),
        'users_count': len(read_json(USERS_FILE)),
        'users': read_json(USERS_FILE)
    })


@csrf_exempt
@api_view(['POST'])
def booking_pay(request):
    """Mark a booking as paid/active"""
    booking_id = request.data.get('booking_id')
    if not booking_id:
        return Response({'ok': False, 'error': 'Missing booking_id'}, status=status.HTTP_400_BAD_REQUEST)

    bookings = read_json(BOOKINGS_FILE)
    updated = False
    for booking in bookings:
        if str(booking.get('id')) == str(booking_id):
            booking['status'] = 'active'
            updated = True
            break
    if not updated:
        return Response({'ok': False, 'error': 'Booking not found'}, status=status.HTTP_404_NOT_FOUND)
    write_json(BOOKINGS_FILE, bookings)
    return Response({'ok': True, 'message': 'Payment successful, booking activated.'})


# ============= URL PATTERNS =============
urlpatterns = [
    # API endpoints
    path('api/register', register, name='register'),
    path('api/register/', register, name='register_slash'),
    path('api/login', login, name='login'),
    path('api/login/', login, name='login_slash'),
    path('api/book', book, name='book'),
    path('api/book/', book, name='book_slash'),
    path('api/bookings', bookings_list, name='bookings'),
    path('api/bookings/<str:email>', bookings_by_email, name='bookings_by_email'),
    path('api/sell', sell, name='sell'),
    path('api/sell/', sell, name='sell_slash'),
    path('api/sell-items', sell_items, name='sell_items'),
    path('api/sell/<int:item_id>', delete_sell_item, name='delete_sell_item'),
    path('api/sell/<int:item_id>/approve', approve_sell_item, name='approve_sell_item'),
    path('api/products', products, name='products'),
    path('api/users', users_list, name='users'),
    path('api/test-data', test_data, name='test_data'),
    path('api/booking/pay/', booking_pay, name='booking_pay'),
    # Static files
    path('', RedirectView.as_view(url='/index.html', permanent=False)),
    path('<path:path>', serve, {'document_root': BASE_DIR / 'public'}),
]


# ============= RUN SERVER =============
if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Starting Stitchora Backend Server")
    print("=" * 60)
    print(f"📁 Base Directory: {BASE_DIR}")
    print(f"📊 Data Directory: {DATA_DIR}")
    print(f"🌐 Server: http://localhost:8000")
    print("=" * 60)
    print("\n✅ Server is running. Press CTRL+C to stop.\n")
    
    sys.argv = ['app.py', 'runserver', '0.0.0.0:8000']
    execute_from_command_line(sys.argv)
