from rest_framework import serializers
from .models import Lodge, Location, Address, Facility, Floor
from django.utils import timezone

class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'

class LocationSerializer(serializers.ModelSerializer):
    address = AddressSerializer()

    class Meta:
        model = Location
        fields = '__all__'

class FloorSerializer(serializers.ModelSerializer):
    vid = serializers.CharField(required=False, allow_blank=True)
    created_date = serializers.DateTimeField(required=False)
    modified_date = serializers.DateTimeField(required=False)

    class Meta:
        model = Floor
        fields = ['vid', 'name', 'created_date', 'modified_date']

    def create(self, validated_data):
        # Set timestamps if not provided
        if not validated_data.get('created_date'):
            validated_data['created_date'] = timezone.now()
        if not validated_data.get('modified_date'):
            validated_data['modified_date'] = timezone.now()
        
        vid = validated_data.get('vid')
        if vid:
            floor, created = Floor.objects.update_or_create(
                vid=vid, 
                defaults=validated_data
            )
        else:
            floor = Floor.objects.create(**validated_data)
        return floor

    def update(self, instance, validated_data):
        # Update modified_date
        validated_data['modified_date'] = timezone.now()
        
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance

class LodgeSerializer(serializers.ModelSerializer):
    location = LocationSerializer()
    facilities = serializers.ListField(
        child=serializers.CharField(), write_only=True
    )
    facilities_display = serializers.SerializerMethodField()

    class Meta:
        model = Lodge
        fields = ['vid', 'name', 'varient', 'created_date', 'modified_date', 'location', 'facilities', 'facilities_display']

    def get_facilities_display(self, obj):
        return [facility.vid for facility in obj.facilities.all()]

    def create_or_update_address(self, data):
        address, _ = Address.objects.update_or_create(id=data.get("id"), defaults=data)
        return address

    def create_or_update_location(self, data):
        address_data = data.pop('address')
        address = self.create_or_update_address(address_data)
        location, _ = Location.objects.update_or_create(id=data.get("id"), defaults={**data, "address": address})
        return location

    def create_or_update_lodge(self, validated_data, user):
        location_data = validated_data.pop('location')
        facilities_vids = validated_data.pop('facilities')

        location = self.create_or_update_location(location_data)

        # Convert facility vids to primary keys
        facilities = Facility.objects.filter(vid__in=facilities_vids)

        vid = validated_data.get("vid")
        lodge_data = {**validated_data, "location": location, "user": user}
        lodge, _ = Lodge.objects.update_or_create(vid=vid, defaults=lodge_data)

        lodge.facilities.set(facilities)
        return lodge

    def create(self, validated_data):
        user = self.context['request'].user
        return self.create_or_update_lodge(validated_data, user)

    def update(self, instance, validated_data):
        user = self.context['request'].user
        return self.create_or_update_lodge(validated_data, user)