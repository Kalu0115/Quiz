from django.shortcuts import render, redirect, get_object_or_404
from .models import Question, Answer
from django.http import HttpResponse

def quiz_list(request):
    categories = Question.objects.values_list("category", flat=True).distinct()
    return render(request, "quiz/quiz_list.html", {"categories": categories})

def attempt_quiz(request, category):
    questions = Question.objects.filter(category=category)
    return render(request, "quiz/attempt_quiz.html", {"questions": questions, "category": category})

def submit_quiz(request, category):
    if request.method == "POST":
        score = 0
        questions = Question.objects.filter(category=category)
        for question in questions:
            selected = request.POST.get(str(question.id))
            if selected:
                answer = Answer.objects.get(id=int(selected))
                if answer.is_correct:
                    score += 1
        return render(request, "quiz/result.html", {"score": score, "total": questions.count(), "category": category})
    return HttpResponse("Invalid request")
