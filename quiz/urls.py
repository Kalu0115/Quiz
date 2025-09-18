from django.urls import path
from . import views

urlpatterns = [
    path("", views.quiz_list, name="quiz_list"),
    path("quiz/<str:category>/", views.attempt_quiz, name="attempt_quiz"),
    path("quiz/<str:category>/submit/", views.submit_quiz, name="submit_quiz"),
]
