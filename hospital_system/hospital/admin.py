from django.contrib import admin
from .models import Department, Doctor, Patient, Appointment, Queue


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "department", "specialization", "experience")
    search_fields = ("name", "department__name")
    list_filter = ("department",)


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "age", "contact")
    search_fields = ("name", "contact")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "doctor", "date", "time", "status")
    list_filter = ("date", "doctor", "status")


@admin.register(Queue)
class QueueAdmin(admin.ModelAdmin):
    list_display = ("id", "doctor", "patient", "token_number", "status", "created_at")
    list_filter = ("doctor", "status")
