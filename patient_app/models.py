from django.db import models

from admin_app.models import DoctorDetails


# Create your models here.
class Patient(models.Model):
    patient_name = models.CharField(max_length=200,null=True)
    age = models.IntegerField()
    place = models.CharField(max_length=200,null=True)
    date_of_birth = models.DateField()
    def __str__(self):
        return self.patient_name
class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(DoctorDetails, on_delete=models.CASCADE)
    appointment_time = models.TimeField()

    def __str__(self):
        return self.doctor
class MedicalHistory(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    diagnoses = models.TextField()
    medications = models.TextField()
    allergies = models.TextField()
    treatment_history = models.TextField()
    def __str__(self):
        return self.patient
class BillingDetails(models.Model):
    doctor_fees = models.TextField()
    lab_fees = models.TextField()
    medicine_fees = models.TextField()
    def __str__(self):
        return self.doctor_fees