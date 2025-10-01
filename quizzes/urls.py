from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import QuizViewSet

# Router automático de DRF
router = DefaultRouter()
router.register(r'quizzes', QuizViewSet, basename='quiz')

urlpatterns = [
    # Versión 1 de la API
    path('v1/', include(router.urls)),
]