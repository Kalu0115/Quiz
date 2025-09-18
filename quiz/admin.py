from django.contrib import admin
from .models import Question, Answer

# Inline so answers appear under questions
class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 4  # number of answer fields to show by default

class QuestionAdmin(admin.ModelAdmin):
    inlines = [AnswerInline]
    list_display = ('text', 'category')
    search_fields = ('text', 'category')

admin.site.register(Question, QuestionAdmin)
