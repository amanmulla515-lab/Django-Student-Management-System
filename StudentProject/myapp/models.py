
from django.db import models
from django.core.validators import MinValueValidator


# 1. Student Model
class Student(models.Model):

    roll_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    date_of_birth = models.DateField()
    address = models.TextField()

    def __str__(self):
        return self.name


# 2. Course Model
class Course(models.Model):

    course_code = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    fees = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.title


# 3. Enrollment Model
class Enrollment(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )

    admission_date = models.DateField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course'],
                name='unique_student_course'
            )
        ]

    def __str__(self):
        return f"{self.student.name} - {self.course.title}"


# 4. Marks Model
class Marks(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='marks'
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    subject = models.CharField(max_length=100)

    marks_obtained = models.PositiveIntegerField(
        validators=[MinValueValidator(0)]
    )

    maximum_marks = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course', 'subject'],
                name='unique_student_course_subject'
            ),
            models.CheckConstraint(
                condition=models.Q(
                    marks_obtained__lte=models.F('maximum_marks')
                ),
                name='marks_not_above_maximum'
            )
        ]

    def __str__(self):
        return f"{self.student.name} - {self.subject}"


# 5. Attendance Model
class Attendance(models.Model):

    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Leave', 'Leave'),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='attendance'
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course', 'date'],
                name='unique_student_course_attendance'
            )
        ]

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"

