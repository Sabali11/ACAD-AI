from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from attempts.views import ExamAttemptViewSet, StudentAnswerViewSet
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

router = DefaultRouter()
router.register(r'exam-attempts', ExamAttemptViewSet, basename='exam-attempt')
router.register(r'student-answers', StudentAnswerViewSet, basename='student-answer')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/accounts/', include('accounts.urls')),
    path('api/exams/', include('exams.urls')),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema')),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema')),
]
