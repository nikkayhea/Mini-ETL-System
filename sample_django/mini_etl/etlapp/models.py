from django.db import models

class StudentRaw(models.Model):
    student_id = models.CharField(max_length=20)
    name = models.CharField(max_length=100, blank=True, null=True)
    course = models.CharField(max_length=50, blank=True, null=True)

class StudentClean(models.Model):
    student_id = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)