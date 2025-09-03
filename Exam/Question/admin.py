from django.contrib import admin
from .models import BackgroundImage, Answer, Question,ScoreSummary
from django.shortcuts import HttpResponseRedirect

@admin.register(BackgroundImage)
class BackgroundImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'image']
    search_fields = ['name']
    list_per_page = 20

@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['participant', 'question', 'selected_option', 'correct_option_display', 'is_correct_display']
    search_fields = ['participant__username', 'question__question_text']
    list_per_page = 25

    def correct_option_display(self, obj):
        return obj.question.correct_option
    correct_option_display.short_description = 'Correct Option'

    def is_correct_display(self, obj):
        return '✅' if obj.is_correct else '❌'
    is_correct_display.short_description = 'Is Correct'


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['id', 'question_text', 'correct_option']
    search_fields = ['question_text']
    list_filter = ['correct_option']
    list_per_page = 25

    
@admin.register(ScoreSummary)
class ScoreSummaryAdmin(admin.ModelAdmin):
    list_display = [
        'participant_username',
        'participant_email',
        'total_questions',
        'answered_questions',
        'score',
        'percentage_score',
        'updated_at'
    ]
    search_fields = ['participant__username']
    list_filter = ['updated_at']
    list_per_page = 50
    ordering = ['-score']  # default sort by score descending

    def participant_username(self, obj):
        return obj.participant.username
    participant_username.short_description = 'Username'

    def participant_email(self, obj):
        return obj.participant.email
    participant_email.short_description = 'Email'

    def percentage_score(self, obj):
        if obj.total_questions > 0:
            return f"{(obj.score / obj.total_questions) * 100:.2f}%"
        return "N/A"
    percentage_score.short_description = 'Percentage'
    percentage_score.admin_order_field = 'score'


