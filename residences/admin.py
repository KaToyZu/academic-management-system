
from django.contrib import admin
from .models import Residence, Building, Floor, Room, Apartment, CommonSpace, AccommodationType, Tariff

admin.site.register(Residence)
admin.site.register(Building)
admin.site.register(Floor)
admin.site.register(Room)
admin.site.register(Apartment)
admin.site.register(CommonSpace)
admin.site.register(AccommodationType)
admin.site.register(Tariff)
