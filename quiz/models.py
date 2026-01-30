from django.db import models

# Create your models here.
class Subject(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name
class Level(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    level_number = models.IntegerField()
    difficulty = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.subject.name} - Level {self.level_number}"
class Question(models.Model):
    level = models.ForeignKey(Level, on_delete=models.CASCADE)
    question_text = models.TextField()
    code_snippet = models.TextField(blank=True, null=True)
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)

    correct_answer = models.CharField(max_length=1)

    def __str__(self):
        return self.question_text[:50]
class LevelProgress(models.Model):
    level = models.ForeignKey(Level, on_delete=models.CASCADE)
    stars = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.level} - {self.stars} stars"
