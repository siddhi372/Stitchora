from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Booking, SellItem, CustomizingClothes
class CustomizingClothesSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomizingClothes
        fields = ['id', 'username', 'email', 'address', 'created_at']
        read_only_fields = ('created_at',)

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']
        )
        return user

class BookingSerializer(serializers.ModelSerializer):
    product_image_url = serializers.SerializerMethodField()

    def get_product_image_url(self, obj):
        # Use the actual product FK, not product_name
        product = getattr(obj, 'product', None)
        if product:
            image = product.images.first() if hasattr(product, 'images') else None
            if image and image.image:
                request = self.context.get('request')
                if request is not None:
                    return request.build_absolute_uri(image.image.url)
                return image.image.url
        return None

    class Meta:
        model = Booking
        fields = [
            'id', 'user', 'username', 'email', 'address', 'product_name',
            'rental_date', 'return_date', 'status', 'created_at', 'product_image_url'
        ]
        read_only_fields = ('user', 'created_at')

class SellItemSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(required=False, allow_null=True)

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        request = self.context.get('request')
        if instance.image and hasattr(instance.image, 'url'):
            if request is not None:
                rep['image_url'] = request.build_absolute_uri(instance.image.url)
            else:
                rep['image_url'] = instance.image.url
        else:
            rep['image_url'] = None
        return rep

    class Meta:
        model = SellItem
        fields = '__all__'
        read_only_fields = ('user',)
