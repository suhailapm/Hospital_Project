from django.urls import path

from patient_app import views

urlpatterns = [
    path('patient_list/', views.patientList, name='patient_list'),
    path('',views.createPatient,name='createPatient'),
    path("book/", views.book_appointment, name="book_appointment"),
    path("payment-success/", views.success, name="success"),
    path("payment-cancel/", views.cancel, name="cancel"),
    path('billingdetails/<int:bill_id>/',views.billingDetails,name='billingdetails'),
    path('billing_success/',views.billing_success,name='billing_success'),
    path('billingcancel/',views.billing_cancel, name='billing_cancel'),
    path('patientbill/',views.patientBilling,name='patientbill'),
    path('billhistory/',views.billingHistory,name='billhistory'),
    path('appointment/',views.createAppointment,name='appointment'),

]