from django.contrib import admin
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('inventario.urls')),  # ✅ Esto conecta todas las rutas del inventario
]