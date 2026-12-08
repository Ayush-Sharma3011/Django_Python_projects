from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)
    instructor = models.CharField(max_length=100)
    duration_weeks = models.IntegerField(default=8)
    fee = models.DecimalField(max_digits=8, decimal_places=2, default=0.0)
    description = models.TextField()

    def __str__(self):
        return f"{self.code} - {self.title}"

class CourseEnquiry(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enquiries')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Enquiry: {self.name} for {self.course.code}"
