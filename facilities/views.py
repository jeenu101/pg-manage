from rest_framework import viewsets
from .models import Facility
from .serializers import FacilitySerializer, CreateFacilitySerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser

class FacilityViewSet(viewsets.ModelViewSet):
    queryset = Facility.objects.all()
    serializer_class = FacilitySerializer 

class CreateFacilityView(APIView):
    parser_classes = (MultiPartParser, FormParser)
    
    def post(self, request):
        serializer = CreateFacilitySerializer(data=request.data)
        if serializer.is_valid():
            facility = serializer.save()
            # Return the complete facility data including the generated vid and image URL
            response_serializer = FacilitySerializer(facility, context={'request': request})
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class FacilityListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        facilities = Facility.objects.all()
        serializer = FacilitySerializer(facilities, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK) 