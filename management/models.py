from django.db import models
from django.core.exceptions import ValidationError

class Company(models.Model):
    name = models.CharField(max_length=255, unique=True)
    address = models.CharField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Employee(models.Model):
    # Bu yerda 'employees' qoldi
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='employees')
    full_name = models.CharField(max_length=255)
    salary = models.DecimalField(max_digits=12, decimal_places=2)
    age = models.IntegerField()
    position = models.CharField(max_length=100)
    hired_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('company', 'full_name')

    def __str__(self):
        return f"{self.full_name} - {self.company.name}"

class Person(models.Model):
    # BU YERDA XATO BOR EDI: related_name o'zgartirildi
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='persons')
    full_name = models.CharField(max_length=255)
    salary = models.DecimalField(max_digits=12, decimal_places=2)
    age = models.IntegerField()
    position = models.CharField(max_length=100)
    hired_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('company', 'full_name')

    def __str__(self):
        return self.full_name


class Book(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='books')
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    quantity = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('company', 'title')

    def __str__(self):
        return self.title