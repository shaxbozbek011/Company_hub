from rest_framework import serializers
from .models import Company, Employee, Book, Person


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = '__all__'


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'

    def validate_salary(self, value):
        if value < 0:
            raise serializers.ValidationError("Ish haqi manfiy bo'lishi mumkin emas!")
        return value

    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError("Xodim kamida 18 yoshda bo'lishi kerak!")
        return value


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'


class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = '__all__'
