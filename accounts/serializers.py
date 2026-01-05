from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Student, Examiner

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'role',
            'date_joined',
        ]
        read_only_fields = ['id', 'date_joined']


class StudentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)  # show user info
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role='STUDENT'),
        source='user',
        write_only=True
    )

    class Meta:
        model = Student
        fields = ['id', 'user', 'user_id', 'matric_no']
        read_only_fields = ['id', 'user']


class ExaminerSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)  # show user info
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role='EXAMINER'),
        source='user',
        write_only=True
    )

    class Meta:
        model = Examiner
        fields = ['id', 'user', 'user_id', 'department']
        read_only_fields = ['id', 'user']
