from django.contrib import admin

# Register your models here.
from .models import (
    Exam,
    Question,
    Option,
    AnswerKey,
    ExamQuestion,
    Enrollment
)

admin.site.register(Exam)
admin.site.register(Question)
admin.site.register(Option)
admin.site.register(AnswerKey)
admin.site.register(ExamQuestion)
admin.site.register(Enrollment)
