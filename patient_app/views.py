import stripe
from django.conf import settings
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

from admin_app.models import DoctorDetails, Facility
from patient_app.forms import PatientForm, BillingForm, AppointmentForm
from patient_app.models import Patient, Appointment, MedicalHistory, BillingDetails


# Create your views here.
def createPatient(request):
    patient=Patient.objects.all()
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request,'patient_app/patient.html',{'patient':patient,'form':form})
def createAppointment(request):
    appointment=Appointment.objects.all()
    if request.method == 'POST':
        form=AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form=AppointmentForm()
    return render(request,'patient_app/appointment.html',{'appointment':appointment,'form':form})
def patientList(request):
    patientDetails = Patient.objects.all()
    doctors = DoctorDetails.objects.all()
    medicalHistory=MedicalHistory.objects.all()
    facility=Facility.objects.all()
    billing = BillingDetails.objects.all()

    return render(request,'patient_app/patient_list.html',{'patientDetails':patientDetails,'doctors':doctors,'medicalHistory':medicalHistory,'facility':facility,'billing':billing})

stripe.api_key = settings.STRIPE_SECRET_KEY


def book_appointment(request):
    session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=[{
            "price_data": {
                "currency": "inr",
                "unit_amount": 100 * 100,  # ₹100
                "product_data": {
                    "name": "Doctor Appointment Booking",
                },
            },
            "quantity": 1,
        }],
        mode="payment",
        success_url=request.build_absolute_uri(reverse('success')),
        cancel_url=request.build_absolute_uri(reverse('cancel'))
    )

    return redirect(session.url, code=303)
def success(request):
    return render(request, "patient_app/success.html")
def cancel(request):
    return render(request, "patient_app/cancel.html")
def patientBilling(request):
    billing=BillingDetails.objects.all()
    if request.method == 'POST':
        form = BillingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form = BillingForm()
    return render(request,'patient_app/billing.html',{'billing':billing,'form':form})
def billingHistory(request):
    billing=BillingDetails.objects.all()
    return render(request,'patient_app/billing_history.html',{'billing':billing})
def billingDetails(request,bill_id):
    billing=BillingDetails.objects.get(id=bill_id)
    if billing:
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{
                "price_data": {
                    "currency": "inr",
                    "unit_amount": (int(billing.doctor_fees)+int(billing.lab_fees)+int(billing.medicine_fees)) * 100  ,  # ₹100
                    "product_data": {
                        "name": "Bill payment",
                    },
                },
                "quantity": 1,
            }],
            mode="payment",
            success_url=request.build_absolute_uri(reverse('billing_success')),
            cancel_url=request.build_absolute_uri(reverse('billing_cancel'))
        )

        return redirect(session.url, code=303)


def billing_success(request):
    return render(request, "patient_app/billing_success.html")


def billing_cancel(request):
    return render(request, "patient_app/billing_cancel.html")