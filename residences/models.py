
from django.db import models

class Residence(models.Model):
    code = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    borough = models.CharField(max_length=100)
    postcode = models.CharField(max_length=20)
    phone = models.CharField(max_length=20)
    email = models.CharField(max_length=100)
    status = models.CharField(max_length=30)

    def __str__(self):
        return self.name


class Building(models.Model):
    code = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    residence = models.ForeignKey(Residence, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Floor(models.Model):
    number = models.IntegerField()
    building = models.ForeignKey(Building, on_delete=models.CASCADE)

    def __str__(self):
        return str(self.number)

class Room(models.Model):
    number = models.CharField(max_length=20)
    floor = models.ForeignKey(Floor, on_delete=models.CASCADE)

    def __str__(self):
        return self.number

class Apartment(models.Model):
    code = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    floor = models.ForeignKey(Floor, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
        
class CommonSpace(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=200)
    residence = models.ForeignKey(Residence, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class AccommodationType(models.Model):
    name = models.CharField(max_length=100)
    capacity = models.IntegerField()
    surface = models.IntegerField()
    private_bathroom = models.BooleanField(default=False)
    furnished = models.BooleanField(default=True)
    accessibility = models.CharField(max_length=100)
    equipment = models.CharField(max_length=200)
    services = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Tariff(models.Model):
    residence = models.ForeignKey(Residence, on_delete=models.CASCADE)
    accommodation_type = models.ForeignKey(AccommodationType, on_delete=models.CASCADE)
    period = models.CharField(max_length=20)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    included_charges = models.CharField(max_length=200)

    def __str__(self):
        return self.accommodation_type.name

class Guarantor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=200)

    def __str__(self):
        return self.first_name + " " + self.last_name

