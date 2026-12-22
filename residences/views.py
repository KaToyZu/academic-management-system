from django.shortcuts import render
from .models import Residence, Building, Floor, Room, Apartment, CommonSpace, AccommodationType, Tariff, Guarantor

def residence_list(request):
    residences = Residence.objects.all()
    return render(request, 'residences/residence_list.html', {
        'residences': residences
    })

def building_list(request):
    buildings = Building.objects.all()

    return render(request, 'residences/building_list.html', {
        'buildings': buildings
    })
def floor_list(request):
    floors = Floor.objects.all()

    return render(request, 'residences/floor_list.html', {
        'floors': floors
    })
def room_list(request):
    rooms = Room.objects.all()

    return render(request, 'residences/room_list.html', {
        'rooms': rooms
    })
def apartment_list(request):
    apartments = Apartment.objects.all()

    return render(request, 'residences/apartment_list.html', {
        'apartments': apartments
    })
def common_space_list(request):
    common_spaces = CommonSpace.objects.all()

    return render(request, 'residences/common_space_list.html', {
        'common_spaces': common_spaces
    })
def accommodation_type_list(request):
    accommodation_types = AccommodationType.objects.all()

    return render(request, 'residences/accommodation_type_list.html', {
        'accommodation_types': accommodation_types
    })
def tariff_list(request):
    tariffs = Tariff.objects.all()
    return render(request, 'residences/tariff_list.html', {
        'tariffs': tariffs
    })
def guarantor_list(request):
    guarantors = Guarantor.objects.all()
    return render(request, 'residences/guarantor_list.html', {
        'guarantors': guarantors
    })