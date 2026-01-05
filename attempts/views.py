from rest_framework.viewsets import ModelViewSet
from .models import StudentAnswer, ExamAttempt
from .serializers import StudentAnswerSerializer, ExamAttemptSerializer

class StudentAnswerViewSet(ModelViewSet):
    queryset = StudentAnswer.objects.all()
    serializer_class = StudentAnswerSerializer

class ExamAttemptViewSet(ModelViewSet):
    queryset = ExamAttempt.objects.all()
    serializer_class = ExamAttemptSerializer
