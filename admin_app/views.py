from urllib import request

from django.shortcuts import render, redirect

from admin_app.forms import DoctorDetailsForm, DoctorNameForm, FacilityForm
from admin_app.models import DoctorDetails, DoctorName, Facility
from patient_app.models import Patient


# Create your views here.
def createFacility(request):
    facility=Facility.objects.all()
    if request.method == 'POST':
        form = FacilityForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('doctorList')
    else:
        form = FacilityForm()
    return render(request,'admin_app/facility.html',{'facility':facility,'form':form})



def createDoctor(request):
    doctorDetails = DoctorDetails.objects.all()
    if request.method == "POST":
        form=DoctorDetailsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('doctorList')
    else:
        form=DoctorDetailsForm()
    return render(request,'admin_app/doctor.html',{'doctorDetails':doctorDetails,'form':form})
def createDoctorName(request):
    if request.method == "POST":
        form=DoctorNameForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('createdoctor')
    else:
        form=DoctorNameForm()
    return render(request,'admin_app/doctor_name.html',{'form':form})
def doctorList(request):
    doctorDetails = DoctorDetails.objects.all()
    facilities=Facility.objects.all()
    return render(request,'admin_app/doctor_list.html',{'doctorDetails':doctorDetails,'facilities':facilities})
def edit(request,doctor_id):
    doctor=DoctorDetails.objects.get(id=doctor_id)
    if request.method=='POST':
        form=DoctorDetailsForm(request.POST,instance=doctor)
        if form.is_valid():
            form.save()
            return redirect('doctorList')
    else:
        form=DoctorDetailsForm(instance=doctor)
        return render(request,'admin_app/edit.html',{'form':form})
def delete(request,doctor_id):
    doctor=DoctorDetails.objects.get(id=doctor_id)
    if request.method=='POST':
        doctor.delete()
        return redirect('doctorList')
    return render(request,'admin_app/delete.html',{'doctor':doctor})
def PatientsDetails(request):
    patients=Patient.objects.all()
    return render(request,'admin_app/patientsDetails.html',{'patients':patients})
def patientDelete(request,id):
    patient=Patient.objects.get(id=id)
    if request.method=='POST':
        patient.delete()
        return redirect('doctorList')
    return render(request,'admin_app/patientdelete.html',{'patient':patient})
