from .serializers import BookingSerializer
from .models import Booking
# List all bookings
from rest_framework.generics import ListAPIView

class BookingListView(ListAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = []
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework import status as drf_status

# ...existing code...

from django.views.decorators.csrf import csrf_exempt

@api_view(['POST'])
@permission_classes([])
@csrf_exempt
def mark_booking_paid(request):
    booking_id = request.data.get('booking_id')
    try:
        booking = RentalBooking.objects.get(id=booking_id, user=request.user)
        booking.status = 'active'
        booking.save()
        return Response({'ok': True, 'message': 'Payment successful, booking activated.'})
    except RentalBooking.DoesNotExist:
        return Response({'ok': False, 'error': 'Booking not found.'}, status=drf_status.HTTP_404_NOT_FOUND)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserRegistrationSerializer, BookingSerializer, SellItemSerializer, CustomizingClothesSerializer
from django.contrib.auth.models import User
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from .models import Booking, SellItem, CustomizingClothes, RentalBooking
# Tailor booking API (Customizing Clothes)
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def tailor_booking(request):
    if request.method == 'POST':
        print("tailor_booking view called")
        try:
            data = {}
            # Handle both FormData and JSON
            if request.content_type.startswith('multipart/form-data'):
                data = request.POST.dict()
                data.update(request.FILES.dict())
            else:
                data = json.loads(request.body)
            
            print(f"Request data: {data}")
            serializer = CustomizingClothesSerializer(data=data)
            if serializer.is_valid():
                serializer.save()
                return JsonResponse(serializer.data, status=201)
            else:
                print(f"Serializer errors: {serializer.errors}")
                return JsonResponse(serializer.errors, status=400)
        except Exception as e:
            print(f"Error: {str(e)}")
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Method not allowed'}, status=405)
from rest_framework import generics, permissions
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.contrib.auth import authenticate

# DRF-based registration, booking, and sell item views only

@method_decorator(csrf_exempt, name='dispatch')
class UserRegistrationView(APIView):
    permission_classes = []
    authentication_classes = []

    def post(self, request, *args, **kwargs):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BookingCreateView(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = []

    def perform_create(self, serializer):
        # Save user and extra fields from request data
        serializer.save(
            user=self.request.user,
            username=self.request.data.get('username', self.request.user.username if self.request.user else ''),
            email=self.request.data.get('email', self.request.user.email if self.request.user else ''),
            address=self.request.data.get('address', ''),
        )

@method_decorator(csrf_exempt, name='dispatch')
class SellItemCreateView(generics.CreateAPIView):
    queryset = SellItem.objects.all()
    serializer_class = SellItemSerializer
    permission_classes = []
    authentication_classes = []
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(user=user)

# LoginView moved to app.py - disabled here to avoid conflicts
# @method_decorator(csrf_exempt, name='dispatch')
# class LoginView(APIView):
#     permission_classes = []
#     authentication_classes = []
#
#     def post(self, request, *args, **kwargs):
#         email = request.data.get('email')
#         password = request.data.get('password')
#         # Find user by email
#         try:
#             user_obj = User.objects.get(email=email)
#             user = authenticate(username=user_obj.username, password=password)
#             if user is not None:
#                 return Response({'ok': True, 'user': {'id': user.id, 'username': user.username, 'email': user.email}})
#             else:
#                 return Response({'ok': False, 'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
#         except User.DoesNotExist:
#             return Response({'ok': False, 'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

from rest_framework.generics import ListAPIView

class SellItemListView(ListAPIView):
    queryset = SellItem.objects.all()
    serializer_class = SellItemSerializer
    permission_classes = []
    authentication_classes = []
    parser_classes = [MultiPartParser, FormParser, JSONParser]
