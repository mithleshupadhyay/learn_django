from django.db import models

# Create your models here.
class Company(models.Model):
    company_id = models.AutoField(
        primary_key=True
    )

    name = models.CharField(
        max_length=50
    )

    location = models.CharField(
        max_length=50
    )

    about = models.TextField()

    type = models.CharField(
        max_length=50,
        choices=(
            ("AI", "AI"),
            ("Software", "Software"),
            ("Education", "Education"),
        ),
    )

    added_date = models.DateTimeField(
        auto_now=True
    )

    active = models.BooleanField(
        default=True
    )

    def __str__(self):  # to show company name instead of id in the employee relationship
        return f"{self.name} -- {self.location}"  
    

class Employee(models.Model):
    name = models.CharField(
        max_length=100
    )

    email = models.CharField(
        max_length=50
    )

    address = models.CharField(
        max_length=200
    )

    phone = models.CharField(
        max_length=10
    )

    about = models.TextField()

    position = models.CharField(
        max_length=50,
        choices=(
            (
                "Software Engineer II",
                "Software Engineer II",
            ),
            (
                "Backend Engineer",
                "Backend Engineer",
            ),
            (
                "AI Engineer",
                "AI Engineer",
            ),
        ),
    )

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return self.name