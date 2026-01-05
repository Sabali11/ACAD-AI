from rest_framework import serializers
from .models import StudentAnswer, ExamAttempt
from exams.models import Question, Option 

class StudentAnswerSerializer(serializers.ModelSerializer):
    question_id = serializers.PrimaryKeyRelatedField(
        queryset=Question.objects.all(), 
        write_only=True,
        source='question'
    )
    selected_option_id = serializers.PrimaryKeyRelatedField(
        queryset=Option.objects.all(),  
        write_only=True,
        source='selected_option'
    )

    class Meta:
        model = StudentAnswer
        fields = ['id', 'question_id', 'selected_option_id', 'answer_text']  

class ExamAttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamAttempt
        fields = ['id', 'student', 'exam', 'score', 'started_at', 'completed_at']
