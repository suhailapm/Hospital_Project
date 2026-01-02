from django import forms

from patient_app.models import Patient, MedicalHistory, BillingDetails, Appointment


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = '__all__'
class BillingForm(forms.ModelForm):
    class Meta:
        model = BillingDetails
        fields = '__all__'
class MedicalForm(forms.ModelForm):
    class Meta:
        model = MedicalHistory
        fields = ['patient','diagnoses', 'medications', 'allergies','treatment_history']
class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = '__all__'