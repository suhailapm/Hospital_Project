from django.db import models

# Create your models here.

from django.db import models

# Create your models here.
class DoctorName(models.Model):
    name = models.CharField(max_length=200,null=True)
    def __str__(self):
        return self.name
class DoctorDetails(models.Model):
    department = models.CharField(max_length=200,null=True)
    date=models.DateField()
    time=models.TimeField()

    doctorname=models.ForeignKey(DoctorName,on_delete=models.CASCADE)

    def __str__(self):
        return self.department
class Facility(models.Model):
    hospital_name = models.CharField(max_length=200,null=True)
    location = models.URLField()
    contact_number = models.CharField(max_length=200,null=True)
    department = models.CharField(max_length=200,null=True)
    working_hours = models.CharField(max_length=200,null=True)
    def __str__(self):
        return self.hospital_name