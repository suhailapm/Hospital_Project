from django.db import models

from patient_app.models import BillingDetails, Patient


# Create your models here.
class Prescription(models.Model):
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE)
    medicines=models.TextField()
    def __str__(self):
        return self.medicines