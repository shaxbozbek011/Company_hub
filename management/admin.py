from django.contrib import admin

from management.models import Company, Person, Book

admin.site.register(Company)
admin.site.register(Person)
admin.site.register(Book)