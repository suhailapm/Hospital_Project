from django import forms

from doctor_app.models import Prescription
from patient_app.models import MedicalHistory


class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = '__all__'