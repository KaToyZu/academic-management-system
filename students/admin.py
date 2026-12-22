
from django.contrib import admin
from .models import Student, Guarantor, Application, Reservation, AccommodationAgreement, CheckInOut, Invoice, Payment, SecurityDeposit
from .models import Student, Guarantor, Application, Reservation, AccommodationAgreement, CheckInOut, Invoice, Payment, SecurityDeposit, MaintenanceRequest
from .models import Student, Guarantor, Application, Reservation, AccommodationAgreement, CheckInOut, Invoice, Payment, SecurityDeposit, MaintenanceRequest, MaintenanceIntervention
from .models import Student, Guarantor, Application, Reservation, AccommodationAgreement, CheckInOut, Invoice, Payment, SecurityDeposit, MaintenanceRequest, MaintenanceIntervention, Complaint
admin.site.register(Student)
admin.site.register(Guarantor)
admin.site.register(Application)
admin.site.register(Reservation)
admin.site.register(AccommodationAgreement)
admin.site.register(CheckInOut)
admin.site.register(Invoice)
admin.site.register(Payment)
admin.site.register(SecurityDeposit)
admin.site.register(MaintenanceRequest)
admin.site.register(MaintenanceIntervention)
admin.site.register(Complaint)
