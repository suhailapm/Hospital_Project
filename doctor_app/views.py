from django.shortcuts import render, redirect

from admin_app.models import DoctorDetails
from doctor_app.forms import PrescriptionForm
from doctor_app.models import Prescription
from patient_app.forms import MedicalForm
from patient_app.models import Patient, MedicalHistory, Appointment


# Create your views here.

def Patients(request):
    patients=Patient.objects.all()
    return render(request,'doctor_app/patients.html',{'patients':patients})
def CreateMedicalHistory(request,id):
    patient = Patient.objects.get(id=id)
    medical = MedicalHistory.objects.all()
    if request.method == 'POST':
        form = MedicalForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patients')
    else:
        form = MedicalForm()
    return render(request, 'doctor_app/create_medical.html', {'medical': medical, 'form': form})
def ViewMedicalHistory(request,id):
    medical = MedicalHistory.objects.get(id=id)
    return render(request, 'doctor_app/view_medical_history.html', {'medical': medical})
def Doctors(request):
    doctors = DoctorDetails.objects.all()

    return render(request, 'doctor_app/doctors.html', {'doctors': doctors})
def createPrescription(request,id):
    patient = Patient.objects.get(id=id)
    prescription = Prescription.objects.all()
    if request.method == 'POST':
        form = PrescriptionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patients')
    else:
        form = PrescriptionForm()
    return render(request, 'doctor_app/create_prescription.html', {'form': form,'prescription': prescription})
def AddAppointment(request):
    appointments = Appointment.objects.all()
    return render(request, 'doctor_app/appointment_details.html', {'appointments': appointments})