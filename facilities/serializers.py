from rest_framework import serializers
from .models import Facility

class FacilitySerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Facility
        fields = ('id', 'vid', 'name', 'type', 'image', 'image_url', 'description')
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None

class CreateFacilitySerializer(serializers.ModelSerializer):
    type = serializers.IntegerField(min_value=1, max_value=2)
    image = serializers.ImageField(required=False, allow_null=True)
    
    class Meta:
        model = Facility
        fields = ('name', 'type', 'image', 'description')

    def create(self, validated_data):
        facility = Facility.objects.create(**validated_data)
        return facility 