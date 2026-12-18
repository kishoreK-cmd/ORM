# Ex01 Django ORM Web Application
## Date:

## AIM
To develop a Django application to store and retrieve data from a Car Inventory Database using Object Relational Mapping(ORM).

## ENTITY RELATIONSHIP DIAGRAM



## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM

```

models.py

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


admin.py


from django.contrib import admin
from .models import Course

admin.site.register(Course)


## OUTPUT
c:\Users\acer\OneDrive\Pictures\Screenshots\orm.png



## RESULT
Thus the program for creating car inventory database database using ORM hass been executed successfully
