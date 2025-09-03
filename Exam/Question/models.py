from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class BackgroundImage(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='backgrounds/')

    def __str__(self):
        return self.name

class Question(models.Model):
    question_text = models.TextField()
    optionA = models.CharField(max_length=200)
    optionB = models.CharField(max_length=200)
    optionC = models.CharField(max_length=200)
    optionD = models.CharField(max_length=200)
    correct_option = models.CharField(max_length=1)  # 'A', 'B', 'C', 'D'

    def __str__(self):
        return self.question_text[:50]

class Answer(models.Model):
    participant = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.CharField(max_length=1, blank=True, null=True)
    is_correct = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.participant.username} - Q{self.question.id} - {self.selected_option or 'Unanswered'}"

class ScoreSummary(models.Model):
    participant = models.OneToOneField(User, on_delete=models.CASCADE)
    total_questions = models.PositiveIntegerField()
    answered_questions = models.PositiveIntegerField()
    score = models.PositiveIntegerField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.participant.username} - Score: {self.score}/{self.total_questions}"

    class Meta:
        verbose_name_plural = "Score Summaries"

# Auto-create ScoreSummary when a new user is created
@receiver(post_save, sender=User)
def create_score_summary(sender, instance, created, **kwargs):
    if created:
        ScoreSummary.objects.create(
            participant=instance,
            total_questions=0,
            answered_questions=0,
            score=0
        )
