
from django.shortcuts import render, redirect
from .models import Student, Application, Reservation, AccommodationAgreement, CheckInOut, Invoice, Payment, SecurityDeposit, MaintenanceRequest, MaintenanceIntervention, Complaint
from .forms import StudentForm, ApplicationStatusForm

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {
        'students': students
    })

def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(request, 'students/student_add.html', {
        'form': form
    })

def student_edit(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_edit.html', {
        'form': form
    })

def student_delete(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {
        'student': student
    })

def application_list(request):
    applications = Application.objects.all()

    return render(request, 'students/application_list.html', {
        'applications': applications
    })

def application_edit(request, id):
    application = Application.objects.get(id=id)

    if request.method == 'POST':
        form = ApplicationStatusForm(
            request.POST,
            instance=application
        )

        if form.is_valid():
            form.save()
            return redirect('application_list')
    else:
        form = ApplicationStatusForm(instance=application)

    return render(request, 'students/application_edit.html', {
        'form': form,
        'application': application
    })

def reservation_list(request):
    reservations = Reservation.objects.all()

    return render(request, 'students/reservation_list.html', {
        'reservations': reservations
    })

def agreement_list(request):
    agreements = AccommodationAgreement.objects.all()

    return render(request, 'students/agreement_list.html', {
        'agreements': agreements
    })

def checkin_list(request):
    records = CheckInOut.objects.all()

    return render(request, 'students/checkin_list.html', {
        'records': records
    })

def invoice_list(request):
    invoices = Invoice.objects.all()

    return render(request, 'students/invoice_list.html', {
        'invoices': invoices
    })

def payment_list(request):
    payments = Payment.objects.all()

    return render(request, 'students/payment_list.html', {
        'payments': payments
    })

def deposit_list(request):
    deposits = SecurityDeposit.objects.all()

    return render(request, 'students/deposit_list.html', {
        'deposits': deposits
    })

def maintenance_list(request):
    maintenance_requests = MaintenanceRequest.objects.all()

    return render(request, 'students/maintenance_list.html', {
        'requests': maintenance_requests
    })

def intervention_list(request):
    interventions = MaintenanceIntervention.objects.all()

    return render(request, 'students/intervention_list.html', {
        'interventions': interventions
    })

def complaint_list(request):
    complaints = Complaint.objects.all()

    return render(request, 'students/complaint_list.html', {
        'complaints': complaints
    })







