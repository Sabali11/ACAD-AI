from django.db import models

# Create your models here.

class ExamAttempt(models.Model):
    student = models.ForeignKey(
        'accounts.Student',
        on_delete=models.CASCADE,
        db_index=True
    )
    exam = models.ForeignKey(
        'exams.Exam',
        on_delete=models.CASCADE,
        db_index=True
    )
    started_at = models.DateTimeField(db_index=True)
    submitted_at = models.DateTimeField(null=True, blank=True, db_index=True)
    score = models.PositiveIntegerField(default=0)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('student', 'exam')
        indexes = [
            models.Index(fields=['student', 'exam']),
            models.Index(fields=['exam', 'started_at']),
        ]

    @property
    def total_score(self):
        return sum(
            answer.marks_awarded or 0
            for answer in self.answers.all()
        )

    def __str__(self):
        return f"{self.student} - {self.exam}"


class StudentAnswer(models.Model):
    attempt = models.ForeignKey(
        ExamAttempt,
        related_name='answers',
        on_delete=models.CASCADE,
        db_index=True
    )
    question = models.ForeignKey(
        'exams.Question',
        on_delete=models.CASCADE,
        db_index=True
    )
    selected_option = models.ForeignKey(
        'exams.Option',
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )
    text_answer = models.TextField(null=True, blank=True)
    marks_awarded = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('attempt', 'question')
        indexes = [
            models.Index(fields=['attempt', 'question']),
        ]

    def __str__(self):
        return f"Answer to {self.question} by {self.attempt.student}"
