from django.contrib import admin

# Register youfrom django.contrib import admin
from .models import Student, Internship

admin.site.register(Student)
admin.site.register(Internship)