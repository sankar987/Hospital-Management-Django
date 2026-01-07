from django.db import models

# -------------------------
# Department Model
# -------------------------
class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


# -------------------------
# Doctor Model
# -------------------------
class Doctor(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="doctors")
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=200, default="General")
    experience = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} - {self.specialization}"


# -------------------------
# Patient Model
# -------------------------
class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=0)
    contact = models.CharField(max_length=20)

    def __str__(self):
        return self.name


# -------------------------
# Appointment Model
# -------------------------
class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="appointments")
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="appointments")
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, default="Waiting")

    def __str__(self):
        return f"Appointment of {self.patient.name} with Dr.{self.doctor.name}"


# -------------------------
# Queue Model
# -------------------------
class Queue(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="queue")
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    token_number = models.IntegerField()
    status = models.CharField(max_length=20, default="Waiting")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Token {self.token_number} - {self.patient.name}"
