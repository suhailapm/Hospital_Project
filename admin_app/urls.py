
from django.urls import path

from admin_app import views

urlpatterns = [
path('createdoctor/',views.createDoctor,name='createdoctor'),
    path('createdoctorname/',views.createDoctorName,name='createdoctorname'),
    path('doctorList/',views.doctorList,name='doctorList'),
    path('edit\<int:doctor_id>/',views.edit,name='edit'),
    path('delete\<int:doctor_id>/',views.delete,name='delete'),
    path('facility/',views.createFacility,name='facility'),
    path('patientsdetails/',views.PatientsDetails,name='patientsdetails'),
    path('patientdelete/<int:id>/',views.patientDelete,name='patientdelete'),
]