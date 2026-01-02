from django import forms

from admin_app.models import DoctorName, DoctorDetails, Facility


class DoctorNameForm(forms.ModelForm):
    class Meta:
        model = DoctorName
        fields = ['name']
class DoctorDetailsForm(forms.ModelForm):
    class Meta:
        model = DoctorDetails
        fields = '__all__'
class FacilityForm(forms.ModelForm):
    class Meta:
        model = Facility
        fields = '__all__'