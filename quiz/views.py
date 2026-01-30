from django.shortcuts import render, redirect
from .models import Subject, Level, Question, LevelProgress
from .models import Question
from django.db.models import Avg
# Create your views here.
def home(request):
    subjects = [
        {"name": "Python", "active": True},
        {"name": "Java", "active": False},
        {"name": "HTML & CSS", "active": False},
        {"name": "JavaScript", "active": False},
        {"name": "SQL", "active": False},
    ]
    return render(request, "quiz/home.html", {"subjects": subjects})
#=============python============#
def python_levels(request):
    python_subject, _ = Subject.objects.get_or_create(name="Python")

    # ensure 15 levels exist (safe guard)
    for i in range(1, 16):
        if i <= 3:
            difficulty = "Easy"
        elif i <= 10:
            difficulty = "Medium"
        else:
            difficulty = "Hard"

        Level.objects.get_or_create(
            subject=python_subject,
            level_number=i,
            difficulty=difficulty
        )

    levels_data = []
    levels = Level.objects.filter(subject=python_subject).order_by("level_number")

    for level in levels:
        #progress = LevelProgress.objects.filter(level=level).first()
        #stars = progress.stars if progress else 0

        # Unlock logic:
        # Level 1 always unlocked
        # Other levels unlocked only if previous level has ≥1 star
        if level.level_number == 1:
            unlocked = True
        else:
            prev_level = Level.objects.get(
                subject=python_subject,
                level_number=level.level_number - 1
            )
            #prev_progress = LevelProgress.objects.filter(level=prev_level).first()
            #unlocked = True if prev_progress and prev_progress.stars >= 1 else False

        levels_data.append({
            "level_number": level.level_number,
            "difficulty": level.difficulty,
           # "stars": stars,
            "unlocked": unlocked
        })

    return render(request, "quiz/python_levels.html", {
        "levels": levels_data
    })
#==========quiz=========#
from django.shortcuts import render, redirect
from .models import Subject, Level, Question, LevelProgress

def level_quiz(request, level_no):
    # Get Python subject
    python_subject, _ = Subject.objects.get_or_create(name="Python")

    # Get level
    level = Level.objects.get(subject=python_subject, level_number=level_no)

    # Get questions
    questions = list(Question.objects.filter(level=level))
    total_questions = len(questions)

    # Initialize session
    if "q_index" not in request.session:
        request.session["q_index"] = 0
        request.session["score"] = 0

    q_index = request.session["q_index"]

    # =====================
    # LEVEL COMPLETED
    # =====================
    if q_index >= total_questions:
        score = request.session.get("score", 0)
        percent = int((score / total_questions) * 100) if total_questions > 0 else 0

        # Star calculation
        if percent >= 90:
            stars = 3
        elif percent >= 60:
            stars = 2
        elif percent >= 40:
            stars = 1
        else:
            stars = 0

        # Save progress
        LevelProgress.objects.update_or_create(
            level=level,
            defaults={"stars": stars}
        )

        # Clear session
        request.session.pop("q_index", None)
        request.session.pop("score", None)

        return render(request, "quiz/level_result.html", {
            "level_number": level.level_number,
            "score": score,
            "total": total_questions,
            "percent": percent,
            "stars": stars,

            # navigation
            "prev_level": level.level_number - 1,
            "next_level": level.level_number + 1,
            "has_prev": level.level_number > 1,
            "has_next": level.level_number < 15,
        })

    # =====================
    # CURRENT QUESTION
    # =====================
    question = questions[q_index]

    # Handle answer submit
    if request.method == "POST":
        user_answer = request.POST.get("answer")

        if user_answer == question.correct_answer:
            request.session["score"] += 1

        request.session["q_index"] += 1
        return redirect(request.path)

    # =====================
    # PROGRESS CALCULATION
    # =====================
    progress = int((q_index / total_questions) * 100) if total_questions > 0 else 0

    # Render question page
    return render(request, "quiz/one_question.html", {
        "level": level,
        "question": question,
        "current": q_index + 1,
        "total": total_questions,
        "progress": progress,
    })


def level_result(request):
    data = request.session.get("result")
    return render(request, "quiz/level_result.html", data)


def progress_summary(request):
    subject = Subject.objects.get(name="Python")
    levels = Level.objects.filter(subject=subject)
    total_levels = levels.count()

    progress_qs = LevelProgress.objects.filter(level__in=levels)

    attempted_levels = progress_qs.count()
    cleared_levels = progress_qs.filter(stars__gte=1).count()
    avg_stars = progress_qs.aggregate(avg=Avg("stars"))["avg"] or 0
    avg_stars = round(avg_stars, 1)

    # Skill rating logic
    if cleared_levels >= 12:
        skill = "Strong"
    elif cleared_levels >= 6:
        skill = "Intermediate"
    elif cleared_levels >= 1:
        skill = "Beginner"
    else:
        skill = "Not Started"

    return render(request, "quiz/progress_summary.html", {
        "subject": subject,
        "total_levels": total_levels,
        "attempted_levels": attempted_levels,
        "cleared_levels": cleared_levels,
        "avg_stars": avg_stars,
        "skill": skill,
    })
def about(request): return render(request,"quiz/about.html")
def privacy(request): return render(request,"quiz/privacy.html")
def terms(request): return render(request,"quiz/terms.html")
def disclaimer(request): return render(request,"quiz/disclaimer.html")
def contact(request): return render(request,"quiz/contact.html")
#============================
def python_skill_test(request):
    return render(request, "quiz/seo/python-skill-test.html")

def python_quiz_beginners(request):
    return render(request, "quiz/seo/python-quiz-for-beginners.html")

def check_python_knowledge(request):
    return render(request, "quiz/seo/check-python-knowledge.html")

def python_mcq_test(request):
    return render(request, "quiz/seo/python-mcq-test.html")

def programming_skill_assessment(request):
    return render(request, "quiz/seo/programming-skill-assessment.html")
