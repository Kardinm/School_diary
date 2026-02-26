from django.db import models


class Subject(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)


    def __str__(self):
        return f"{self.name} - {self.subject.name}"


class Class(models.Model):
    name = models.CharField(max_length=50)


    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    student_class = models.ForeignKey(Class, on_delete=models.CASCADE)


    def __str__(self):
        return f"{self.name} ({self.student_class.name})"


class Schedule(models.Model):
    day_of_week = models.CharField(max_length=20)
    lesson_number = models.IntegerField()
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    class_group = models.ForeignKey(Class, on_delete=models.CASCADE)


    def __str__(self):
        return f"{self.day_of_week}, урок {self.lesson_number}: {self.subject.name}"


class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade = models.IntegerField()
    date = models.DateField()


    def __str__(self):
        return f"{self.student.name}: {self.grade} з {self.subject.name}"