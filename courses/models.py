from django.db import models

class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    course_name = models.CharField(max_length=100)
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    duration = models.IntegerField()
    fee = models.IntegerField()

    def __str__(self):
        return self.course_name