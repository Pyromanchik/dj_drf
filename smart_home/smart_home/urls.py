from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('measurement.urls')),  # Все маршруты будут начинаться с /api/
]