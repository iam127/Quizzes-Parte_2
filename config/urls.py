from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Panel de administración de Django
    path('admin/', admin.site.urls),
    
    # API de quizzes
    path('api/', include('quizzes.urls')),
    
    # Interfaz de autenticación de DRF (para navegador)
    path('api-auth/', include('rest_framework.urls')),
]