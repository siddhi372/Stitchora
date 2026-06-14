from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from . import views
# from .views import LoginView  # Disabled - using app.py LoginView instead
from .views import mark_booking_paid, BookingListView

urlpatterns = [
    # DRF endpoints for new models only
    path('register/', views.UserRegistrationView.as_view(), name='api_register'),
    path('book/', views.BookingCreateView.as_view(), name='api_book'),
    path('sell/', csrf_exempt(views.SellItemCreateView.as_view()), name='api_sell'),
    # path('login/', LoginView.as_view(), name='api_login'),  # Disabled - using app.py instead
    path('booking/pay/', mark_booking_paid, name='api_booking_pay'),
    path('bookings/', BookingListView.as_view(), name='api_bookings'),
    path('tailor-booking/', views.tailor_booking, name='api_tailor_booking'),
    path('sell-items/', views.SellItemListView.as_view(), name='api_sell_items'),
]
