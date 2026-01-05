from rest_framework import serializers
from .models import Exam, Question, Option, AnswerKey, ExamQuestion, Enrollment
from accounts.serializers import StudentSerializer, ExaminerSerializer
from accounts.models import Student


class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = ['id', 'text', 'question']


class QuestionSerializer(serializers.ModelSerializer):
    options = OptionSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'question_type', 'marks', 'options']


class AnswerKeySerializer(serializers.ModelSerializer):
    question = QuestionSerializer(read_only=True)
    correct_option = OptionSerializer(read_only=True)

    class Meta:
        model = AnswerKey
        fields = ['id', 'question', 'correct_option', 'correct_text']


class ExamSerializer(serializers.ModelSerializer):
    created_by = ExaminerSerializer(read_only=True)

    class Meta:
        model = Exam
        fields = ['id', 'title', 'duration_minutes', 'total_marks',
                  'starts_at', 'ends_at', 'created_by']


class ExamQuestionSerializer(serializers.ModelSerializer):
    question = QuestionSerializer(read_only=True)
    exam = ExamSerializer(read_only=True)

    class Meta:
        model = ExamQuestion
        fields = ['id', 'exam', 'question', 'order']


class EnrollmentSerializer(serializers.ModelSerializer):
    student_id = serializers.PrimaryKeyRelatedField(
        queryset=Student.objects.all(),
        write_only=True,
        source='student'
    )
    exam_id = serializers.PrimaryKeyRelatedField(
        queryset=Exam.objects.all(),
        write_only=True,
        source='exam'
    )
    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'exam', 'enrolled_at', 'student_id', 'exam_id']
        read_only_fields = ['id', 'student', 'exam', 'enrolled_at']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # dynamically set queryset for write-only fields
        from accounts.models import Student
        self.fields['student_id'].queryset = Student.objects.all()
        self.fields['exam_id'].queryset = Exam.objects.all()
