from django.contrib.auth.models import User
from django.db import models
from residences.models import Residence
from universities.models import University
from residences.models import Room

class Student(models.Model):
    user = models.OneToOneField(
    User,
    on_delete=models.CASCADE,
    null=True,
    blank=True
)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    date_of_birth = models.DateField()
    nationality = models.CharField(max_length=50)
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    guarantor = models.ForeignKey('Guarantor', on_delete=models.CASCADE)
    def __str__(self):
        return self.first_name + " " + self.last_name


class Guarantor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=200)

    def __str__(self):
        return self.first_name + " " + self.last_name

class Application(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    accommodation_type = models.ForeignKey('residences.AccommodationType', on_delete=models.CASCADE)
    residence = models.ForeignKey('residences.Residence', on_delete=models.CASCADE)
    arrival_date = models.DateField()
    period = models.CharField(max_length=50)
    budget = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=30)

    def __str__(self):
        return str(self.student)

class Reservation(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE)
    reservation_date = models.DateField()
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=30)

    def __str__(self):
        return str(self.application)

class AccommodationAgreement(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)
    agreement_date = models.DateField()
    start_date = models.DateField()
    end_date = models.DateField()
    rent_amount = models.DecimalField(max_digits=8, decimal_places=2)
    deposit_amount = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=30)

    def __str__(self):
        return str(self.reservation)

class CheckInOut(models.Model):
    agreement = models.ForeignKey(AccommodationAgreement, on_delete=models.CASCADE)
    check_in_date = models.DateField()
    check_out_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return str(self.agreement)

class Invoice(models.Model):
    agreement = models.ForeignKey(AccommodationAgreement, on_delete=models.CASCADE)
    invoice_number = models.CharField(max_length=30)
    invoice_date = models.DateField()
    due_date = models.DateField()
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=30)

    def __str__(self):
        return self.invoice_number
class Payment(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE)
    payment_date = models.DateField()
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    method = models.CharField(max_length=50)
    reference = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return str(self.invoice)
        
class SecurityDeposit(models.Model):
    agreement = models.ForeignKey(AccommodationAgreement, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    deposit_date = models.DateField()
    refund_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    status = models.CharField(max_length=30)

    def __str__(self):
        return str(self.agreement)

class MaintenanceRequest(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    residence = models.ForeignKey(Residence, on_delete=models.CASCADE)
    category = models.CharField(max_length=100)
    description = models.TextField()
    urgency = models.CharField(max_length=30)
    status = models.CharField(max_length=30)
    request_date = models.DateField()

    def __str__(self):
        return str(self.id)

class MaintenanceIntervention(models.Model):
    request = models.ForeignKey(MaintenanceRequest, on_delete=models.CASCADE)
    technician = models.CharField(max_length=100)
    intervention_date = models.DateField()
    diagnosis = models.TextField()
    actions = models.TextField()
    duration = models.IntegerField()
    observations = models.TextField(blank=True)

    def __str__(self):
        return str(self.request)

class Complaint(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    residence = models.ForeignKey(Residence, on_delete=models.CASCADE)
    subject = models.CharField(max_length=150)
    description = models.TextField()
    complaint_date = models.DateField()
    status = models.CharField(max_length=30)

    def __str__(self):
        return self.subject
