from django.urls import path
from . import views

app_name = "quiz"

urlpatterns = [
    path("", views.home, name="home"),
    path("python/", views.python_levels, name="python_levels"),
    path("python/level/<int:level_no>/", views.level_quiz, name="level_quiz"),
    path("python/result/", views.level_result, name="level_result"),
    path("python/progress/", views.progress_summary, name="progress_summary"),
       # SEO pages
    path("python-skill-test/", views.python_skill_test),
    path("python-quiz-for-beginners/", views.python_quiz_beginners),
    path("check-python-knowledge/", views.check_python_knowledge),
    path("python-mcq-test/", views.python_mcq_test),
    path("programming-skill-assessment/", views.programming_skill_assessment),
    # legal pages
    path("about/", views.about, name="about"),
    path("privacy/", views.privacy, name="privacy"),
    path("terms/", views.terms, name="terms"),
    path("disclaimer/", views.disclaimer, name="disclaimer"),
    path("contact/", views.contact, name="contact"),




]