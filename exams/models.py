from django.db import models

# Create your models here.
class Exam(models.Model):
    title = models.CharField(max_length=255)
    duration_minutes = models.PositiveIntegerField()
    total_marks = models.PositiveIntegerField()

    starts_at = models.DateTimeField(db_index=True)
    ends_at = models.DateTimeField(db_index=True)

    created_by = models.ForeignKey(
        'accounts.Examiner',
        on_delete=models.SET_NULL,
        null=True,
        db_index=True
    )

    class Meta:
        indexes = [
            models.Index(fields=['starts_at', 'ends_at']),
            models.Index(fields=['created_by', 'starts_at']),
        ]

    def __str__(self):
        return f"{self.title} by {self.created_by}"

MCQ = 'MCQ'
SHORT = 'SHORT'
ESSAY = 'ESSAY'

QUESTION_TYPES = [
    (MCQ, 'Multiple Choice'),
    (SHORT, 'Short Text'),
    (ESSAY, 'Essay'),
]

class Question(models.Model):
    text = models.TextField()
    question_type = models.CharField(
        max_length=10,
        choices=QUESTION_TYPES,
        db_index=True
    )
    marks = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.get_question_type_display()} Question: {self.text[:50]}"


class Option(models.Model):
    question = models.ForeignKey(
        Question, related_name='options', on_delete=models.CASCADE
    )
    text = models.CharField(max_length=255)

    def __str__(self):
        return f"Option for QID {self.question.id}: {self.text}"
    

class AnswerKey(models.Model):
    question = models.OneToOneField(
        Question, on_delete=models.CASCADE
    )
    correct_option = models.ForeignKey(
        Option, on_delete=models.SET_NULL, null=True, blank=True
    )
    correct_text = models.TextField(null=True, blank=True)

    def __str__(self):
        if self.correct_option:
            return f"AnswerKey for QID {self.question.id}: Option {self.correct_option.text}"
        return f"AnswerKey for QID {self.question.id}: Text Answer"
    

class ExamQuestion(models.Model):
    exam = models.ForeignKey(
        Exam, on_delete=models.CASCADE, db_index=True
    )
    question = models.ForeignKey(
        Question, on_delete=models.CASCADE, db_index=True
    )
    order = models.PositiveIntegerField(db_index=True)

    class Meta:
        unique_together = ('exam', 'question')
        indexes = [
            models.Index(fields=['exam', 'order']),
        ]

    def __str__(self):
        return f"QID {self.question.id} in Exam {self.exam.title} (Order {self.order})"


class Enrollment(models.Model):
    student = models.ForeignKey(
        'accounts.Student',
        on_delete=models.CASCADE,
        db_index=True
    )
    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        db_index=True
    )
    enrolled_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        unique_together = ('student', 'exam')
        indexes = [
            models.Index(fields=['student', 'exam']),
        ]

    def __str__(self):
        return f"{self.student.user.username} enrolled in {self.exam.title}"
