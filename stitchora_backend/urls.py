"""
URL configuration for stitchora_backend project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from django.views.generic import RedirectView
from django.urls import re_path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('', RedirectView.as_view(url='/index.html', permanent=False)),
]

# Serve static and media files in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # Serve public directory for requests that look like static files (contain a dot)
    from django.views.static import serve
    urlpatterns += [
        re_path(r'^(?!api/|admin/)(?P<path>.+\.[a-zA-Z0-9]+)$', serve, {'document_root': settings.BASE_DIR / 'public'}),
    ]
