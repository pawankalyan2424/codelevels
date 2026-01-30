from django.contrib import admin

# Register your models here.
from .models import Subject, Level, Question, LevelProgress

admin.site.register(Subject)
admin.site.register(Level)
admin.site.register(Question)
admin.site.register(LevelProgress)