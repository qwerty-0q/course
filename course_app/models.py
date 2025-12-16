from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator

RoleChoices = (
('teacher', 'teacher'),
('students','students')
)

class UserProfile(AbstractUser):
    user_photo = models.ImageField(upload_to='user_images')
    user_name  = models.CharField(max_length=100)
    status =  models.CharField(max_length=100, choices=RoleChoices)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'

class Student(models.Model):
    age = models.PositiveIntegerField(validators=[MinValueValidator(16),
                                      MaxValueValidator(30)])
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=RoleChoices, default='students')

class Teacher(UserProfile):
    bio = models.TextField(null=True, blank=True)
    role = models.CharField(max_length=20, choices=RoleChoices, default='teacher')


class StudentNetwork(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    network_name = models.CharField(max_length=100)
    network_url = models.URLField()


class TeacherNetwork(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    network_name = models.CharField(max_length=100)
    network_url = models.URLField()


class Category(models.Model):
    category_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    subcategory_name = models.CharField(max_length=100, unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.category},{self.subcategory_name}'


class Language(models.Model):
    language_name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.language_name


class Course(models.Model):
    course_name = models.CharField(max_length=100)
    description = models.ForeignKey(Student, on_delete=models.CASCADE)
    subcategory = models.ManyToManyField(SubCategory)
    LevelChoices = (
    ('easy','easy'),
    ('medium','medium'),
    ('advanced', 'advanced'))
    level = models.CharField(max_length=30,choices=LevelChoices)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    created_by = models.ForeignKey(UserProfile, on_delete=models.CASCADE, verbose_name='Автор')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    course_photo = models.ImageField(upload_to='course_images/')
    language = models.ForeignKey(Language, on_delete=models.CASCADE)
    is_certificate = models.BooleanField(default=False)

    def __str__(self):
        return self.course_name



class Chapter(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    chapter_name = models.CharField(max_length=120)

    def __str__(self):
        return f'{self.course},{self.chapter_name}'

class Lesson(models.Model):
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)
    lesson_image = models.ImageField(upload_to='lesson_images')
    lesson_name = models.CharField(max_length=100)
    lesson_file = models.FileField(upload_to='lesson_files', null=True, blank=True)
    lesson_video = models.FileField(upload_to='lesson_videos', null=True, blank=True)

    def __str__(self):
        return f'{self.chapter},{self.lesson_name}'

class Assignment(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    due_data = models.DateTimeField(verbose_name='Дедлайн')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f'{self.lesson},{self.title}'


class Exam(models.Model):
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)
    exam_name = models.CharField(max_length=100)
    duration = models.DurationField()

    def __str__(self):
        return f'{self.chapter},{self.exam_name}'

class Questions(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    questions_name = models.CharField(max_length=100)
    score = models.PositiveIntegerField(choices=[(i, str(i))for i in range(1,6)])

    def __str__(self):
        return self.questions_name

class Option(models.Model):
    questions = models.ForeignKey(Questions,on_delete=models.CASCADE)
    option_name = models.CharField(max_length=150, verbose_name='Вариант')
    option_type = models.BooleanField(default=False)

    def __str__(self):
        return self.option_name

class Certificate(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    certificate_file = models.FileField(upload_to='certificate')
    issued_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.student},{self.course}'


class Review(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    stars = models.PositiveIntegerField(choices=[(i, str(i))for i in range(1,6)])
    commit = models.TextField()
    created_data = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.student},{self.course},{self.stars}'

class ReviewLike(models.Model):
    review = models.ForeignKey(Review, on_delete=models.CASCADE)
    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    like = models.BooleanField(null=True,blank=True)
    dislike = models.BooleanField(null=True,blank=True)

    def __str__(self):
        return f'{self.student},{self.like},{self.dislike}'

