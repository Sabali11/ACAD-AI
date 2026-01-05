from django.contrib import admin

# Register your models here.
from .models import ExamAttempt, StudentAnswer

admin.site.register(ExamAttempt)
admin.site.register(StudentAnswer)
