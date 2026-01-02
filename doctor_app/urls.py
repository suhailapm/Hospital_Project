from django.urls import path

from doctor_app import views

urlpatterns = [
path('patient/',views.Patients,name='patients'),
    path('createmedical/<int:id>/',views.CreateMedicalHistory,name='createmedical'),
    path('viewmedical/<int:id>/',views.ViewMedicalHistory,name='viewmedical'),
    path('doctors/',views.Doctors,name='doctors'),
    path('createprescription/<int:id>/',views.createPrescription,name='createprescription'),
    path('appointments/',views.AddAppointment,name='appointments'),
]