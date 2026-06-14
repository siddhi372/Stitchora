from django.contrib import admin
from .models import Booking, SellItem, CustomizingClothes

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'address', 'product_name', 'rental_date', 'return_date', 'status', 'created_at')
    search_fields = ('username', 'email', 'product_name')
    list_filter = ('status', 'rental_date', 'return_date')
    fieldsets = (
        (None, {
            'fields': ('user', 'username', 'email', 'address', 'product_name', 'rental_date', 'return_date', 'status', 'created_at')
        }),
    )


@admin.register(CustomizingClothes)
class CustomizingClothesAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'address', 'created_at')
    search_fields = ('username', 'email', 'address')
    list_filter = ('created_at',)
    readonly_fields = ('username', 'email', 'address', 'created_at')

from django.utils.html import format_html

@admin.register(SellItem)
class SellItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'item_name', 'price', 'is_approved', 'created_at', 'image_tag')
    search_fields = ('user__username', 'item_name')
    list_filter = ('is_approved', 'created_at')
    readonly_fields = ('image_tag',)

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height:60px;max-width:60px;object-fit:cover;" />', obj.image.url)
        return ""
    image_tag.short_description = 'Image Preview'
