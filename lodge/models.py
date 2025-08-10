from django.db import models
from django.contrib.auth.models import User
from facilities.models import Facility

class Address(models.Model):
    name = models.CharField(max_length=255)
    thoroughfare = models.CharField(max_length=255)
    locality = models.CharField(max_length=255)
    subLocality = models.CharField(max_length=255)
    administrativeArea = models.CharField(max_length=255)
    subAdministrativeArea = models.CharField(max_length=255)
    postalCode = models.CharField(max_length=20)
    country = models.CharField(max_length=100)
    isoCountryCode = models.CharField(max_length=10)
    countryCode = models.CharField(max_length=10)

class Location(models.Model):
    latitude = models.FloatField()
    longitude = models.FloatField()
    address = models.ForeignKey(Address, on_delete=models.CASCADE)

class Floor(models.Model):
    vid = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=255)
    order = models.IntegerField(default=0)
    created_date = models.DateTimeField()
    modified_date = models.DateTimeField()

    class Meta:
        ordering = ['order', 'name']

    def save(self, *args, **kwargs):
        if not self.vid:
            last_floor = Floor.objects.all().order_by('id').last()
            if last_floor and last_floor.vid:
                last_id = int(last_floor.vid[2:])
                new_id = f'FL{last_id + 1:03d}'
            else:
                new_id = 'FL001'
            self.vid = new_id
        
        # Auto-assign order if not provided or is 0
        if not self.order or self.order == 0:
            last_order = Floor.objects.all().aggregate(models.Max('order'))['order__max']
            self.order = (last_order or 0) + 1
            
        super().save(*args, **kwargs)

class Lodge(models.Model):
    vid = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=255)
    varient = models.IntegerField()
    created_date = models.DateTimeField()
    modified_date = models.DateTimeField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    facilities = models.ManyToManyField(Facility)

    def save(self, *args, **kwargs):
        if not self.vid:
            last_lodge = Lodge.objects.all().order_by('id').last()
            if last_lodge and last_lodge.vid:
                last_id = int(last_lodge.vid[5:])
                new_id = f'LODGE{last_id + 1:03d}'
            else:
                new_id = 'LODGE001'
            self.vid = new_id
        super().save(*args, **kwargs)