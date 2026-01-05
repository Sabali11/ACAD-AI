from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied, ValidationError
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

from .models import Exam, Question, Option, Enrollment
from .serializers import (
    ExamSerializer, QuestionSerializer,
    OptionSerializer, EnrollmentSerializer
)
from .permissions import IsExaminerOrReadOnly


@method_decorator(cache_page(60 * 5), name='list')
@method_decorator(cache_page(60 * 5), name='retrieve')
class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.select_related('created_by')
    serializer_class = ExamSerializer
    permission_classes = [IsExaminerOrReadOnly]


@method_decorator(cache_page(60 * 10), name='list')
class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = [IsExaminerOrReadOnly]


class OptionViewSet(viewsets.ModelViewSet):
    queryset = Option.objects.select_related('question')
    serializer_class = OptionSerializer
    permission_classes = [IsExaminerOrReadOnly]


class EnrollmentViewSet(viewsets.ModelViewSet):
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        qs = Enrollment.objects.select_related('student', 'exam')

        if getattr(user, 'role', None) == 'STUDENT':
            return qs.filter(student__user=user)

        return qs

    def perform_create(self, serializer):
        user = self.request.user

        if getattr(user, 'role', None) != 'STUDENT':
            raise PermissionDenied("Only students can enroll themselves.")

        student = user.student
        exam = serializer.validated_data['exam']

        if Enrollment.objects.filter(student=student, exam=exam).exists():
            raise ValidationError("You are already enrolled in this exam.")

        serializer.save(student=student)
