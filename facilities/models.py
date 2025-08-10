from django.db import models
import os

def facility_image_path(instance, filename):
    # Generate file path: facilities/images/facility_name_timestamp.ext
    name, ext = os.path.splitext(filename)
    return f'facilities/images/{instance.name}_{instance.id}{ext}'

class Facility(models.Model):
    FACILITY_TYPE_CHOICES = [
        (1, 'PG'),
        (2, 'Room'),
    ]
    
    vid = models.CharField(max_length=10, unique=True, blank=True)
    name = models.CharField(max_length=100)
    type = models.IntegerField(choices=FACILITY_TYPE_CHOICES, default=1)
    image = models.ImageField(upload_to=facility_image_path, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.vid:
            last_facility = Facility.objects.all().order_by('id').last()
            if last_facility:
                last_id = int(last_facility.vid[2:])
                new_id = f'FF{last_id + 1:03d}'
            else:
                new_id = 'FF001'
            self.vid = new_id
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name 