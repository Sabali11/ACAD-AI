from rest_framework.routers import DefaultRouter
from .views import ExamViewSet  # make sure you have this ViewSet

router = DefaultRouter()
router.register(r'exams', ExamViewSet, basename='exam')

urlpatterns = router.urls
