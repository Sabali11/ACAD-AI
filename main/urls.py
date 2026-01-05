from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from attempts.views import ExamAttemptViewSet, StudentAnswerViewSet

# Create a DRF router and register your viewsets
router = DefaultRouter()
router.register(r'exam-attempts', ExamAttemptViewSet, basename='exam-attempt')
router.register(r'student-answers', StudentAnswerViewSet, basename='student-answer')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),  # all DRF endpoints will be under /api/
]

