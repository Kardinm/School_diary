from flask import Flask, render_template, request, redirect, url_for
import os
import django

os.environ.setdefault(key='DJANGO_SETTINGS_MODULE', value='school_diary.settings')
django.setup()

from diary.models import Subject, Teacher, Class, Student, Schedule, Grade


app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/subjects')
def subjects():
    all_subjects = Subject.objects.all()

    return render_template('subjects.html', subjects=all_subjects)


@app.route('/add_subject', methods=['POST'])
def add_subject():
    name = request.form.get('name')
    if name:
        Subject.objects.create(name=name)

    return redirect(url_for('subjects'))


@app.route('/delete_subject/<id>')
def delete_subject(id):
    Subject.objects.get(id=id).delete()

    return redirect(url_for('subjects'))


@app.route('/teachers')
def teachers():
    all_teachers = Teacher.objects.all()
    all_subjects = Subject.objects.all()

    return render_template('teachers.html', teachers=all_teachers, subjects=all_subjects)


@app.route('/add_teacher', methods=['POST'])
def add_teacher():
    name = request.form.get('name')
    subject_id = request.form.get('subject_id')
    if name and subject_id:
        subject = Subject.objects.get(id=subject_id)
        Teacher.objects.create(name=name, subject=subject)

    return redirect(url_for('teachers'))


@app.route('/delete_teacher/<id>')
def delete_teacher(id):
    Teacher.objects.get(id=id).delete()

    return redirect(url_for('teachers'))


@app.route('/classes')
def classes():
    all_classes = Class.objects.all()

    return render_template('classes.html', classes=all_classes)


@app.route('/add_class', methods=['POST'])
def add_class():
    name = request.form.get('name')
    if name:
        Class.objects.create(name=name)

    return redirect(url_for('classes'))


@app.route('/delete_class/<id>')
def delete_class(id):
    Class.objects.get(id=id).delete()

    return redirect(url_for('classes'))


@app.route('/students')
def students():
    all_students = Student.objects.all()
    all_classes = Class.objects.all()

    return render_template('students.html', students=all_students, classes=all_classes)


@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form.get('name')
    class_id = request.form.get('class_id')
    if name and class_id:
        student_class = Class.objects.get(id=class_id)
        Student.objects.create(name=name, student_class=student_class)

    return redirect(url_for('students'))


@app.route('/delete_student/<id>')
def delete_student(id):
    Student.objects.get(id=id).delete()

    return redirect(url_for('students'))


@app.route('/schedule')
def schedule():
    all_schedule = Schedule.objects.all()
    all_subjects = Subject.objects.all()
    all_teachers = Teacher.objects.all()
    all_classes = Class.objects.all()
    days = ['Понеділок', 'Вівторок', 'Середа', 'Четвер', "П'ятниця"]

    return render_template('schedule.html', 
                        schedule=all_schedule,
                        subjects=all_subjects,
                        teachers=all_teachers,
                        classes=all_classes,
                        days=days)


@app.route('/add_schedule', methods=['POST'])
def add_schedule():
    day = request.form.get('day')
    lesson_num = request.form.get('lesson_number')
    subject_id = request.form.get('subject_id')
    teacher_id = request.form.get('teacher_id')
    class_id = request.form.get('class_id')
    
    if all([day, lesson_num, subject_id, teacher_id, class_id]):
        Schedule.objects.create(
            day_of_week=day,
            lesson_number=int(lesson_num),
            subject_id=subject_id,
            teacher_id=teacher_id,
            class_group_id=class_id
        )

    return redirect(url_for('schedule'))


@app.route('/delete_schedule/<id>')
def delete_schedule(id):
    Schedule.objects.get(id=id).delete()

    return redirect(url_for('schedule'))


@app.route('/grades')
def grades():
    all_grades = Grade.objects.all()
    all_students = Student.objects.all()
    all_subjects = Subject.objects.all()

    return render_template('grades.html', 
                         grades=all_grades,
                         students=all_students,
                         subjects=all_subjects)


@app.route('/add_grade', methods=['POST'])
def add_grade():
    student_id = request.form.get('student_id')
    subject_id = request.form.get('subject_id')
    grade_value = request.form.get('grade')
    date = request.form.get('date') 
    
    if all([student_id, subject_id, grade_value, date]):
        student = Student.objects.get(id=student_id)
        subject = Subject.objects.get(id=subject_id)
        Grade.objects.create(
            student=student,
            subject=subject,
            grade=int(grade_value),
            date=date
        )

    return redirect(url_for('grades'))


@app.route('/delete_grade/<id>')
def delete_grade(id):
    Grade.objects.get(id=id).delete()
    
    return redirect(url_for('grades'))


@app.route('/search')
def search():
    all_students = Student.objects.all()
    all_classes = Class.objects.all()
    all_teachers = Teacher.objects.all()
    days = ['Понеділок', 'Вівторок', 'Середа', 'Четвер', "П'ятниця"]
    
    search_type = request.args.get('type') 
    day = request.args.get('day')
    id = request.args.get('id')
    
    schedule_results = []
    student_grades = []
    selected_name = None
    
    if search_type and day and id:
        if search_type == 'student':
            student = Student.objects.get(id=id)
            selected_name = student.name


            schedule_results = Schedule.objects.filter(
                class_group=student.student_class,
                day_of_week=day
            ).order_by('lesson_number')
            
            student_grades = Grade.objects.filter(student=student).order_by('-date')
            
        elif search_type == 'class':
            class_group = Class.objects.get(id=id)
            selected_name = class_group.name

            schedule_results = Schedule.objects.filter(
                class_group=class_group,
                day_of_week=day
            ).order_by('lesson_number')
            
        elif search_type == 'teacher':
            teacher = Teacher.objects.get(id=id)
            selected_name = teacher.name
            schedule_results = Schedule.objects.filter(
                teacher=teacher,
                day_of_week=day
            ).order_by('lesson_number')
    
    return render_template('search.html',
                        students=all_students,
                        classes=all_classes,
                        teachers=all_teachers,
                        days=days,
                        schedule_results=schedule_results,
                        grades=student_grades,
                        search_type=search_type,
                        selected_day=day,
                        selected_name=selected_name)


if __name__ == '__main__':
    app.run(debug=True)

