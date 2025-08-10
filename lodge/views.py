from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import Lodge, Floor
from .serializers import LodgeSerializer, FloorSerializer

class DeleteFloorView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        floor_vid = request.data.get('floor_vid')
        
        if not floor_vid:
            return Response({"error": "floor_vid is required."}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            floor = Floor.objects.get(vid=floor_vid)
            floor.delete()
            return Response({
                "message": f"Floor with VID {floor_vid} deleted successfully"
            }, status=status.HTTP_200_OK)
        except Floor.DoesNotExist:
            return Response({
                "error": f"Floor with VID {floor_vid} does not exist."
            }, status=status.HTTP_404_NOT_FOUND)

class ReorderFloorsView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        floor_vids = request.data.get('floor_vids', [])
        
        if not floor_vids:
            return Response({"error": "floor_vids list is required."}, status=status.HTTP_400_BAD_REQUEST)
        
        if not isinstance(floor_vids, list):
            return Response({"error": "floor_vids must be a list."}, status=status.HTTP_400_BAD_REQUEST)
        
        # Validate that all floor VIDs exist
        existing_floors = Floor.objects.filter(vid__in=floor_vids)
        existing_vids = set(existing_floors.values_list('vid', flat=True))
        missing_vids = set(floor_vids) - existing_vids
        
        if missing_vids:
            return Response({
                "error": f"Floors with VIDs {list(missing_vids)} do not exist."
            }, status=status.HTTP_404_NOT_FOUND)
        
        # Update order for each floor based on the list position
        for index, vid in enumerate(floor_vids, start=1):
            floor = Floor.objects.get(vid=vid)
            floor.order = index
            floor.save()
        
        # Return the updated floors in the new order
        updated_floors = Floor.objects.filter(vid__in=floor_vids).order_by('order')
        serializer = FloorSerializer(updated_floors, many=True)
        
        return Response({
            "message": "Floors reordered successfully",
            "floors": serializer.data
        }, status=status.HTTP_200_OK)

class CreateOrUpdateFloorView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        vid = request.data.get('vid')

        if vid:
            try:
                floor = Floor.objects.get(vid=vid)
                serializer = FloorSerializer(floor, data=request.data)
            except Floor.DoesNotExist:
                return Response({"error": "Floor with vid does not exist."}, status=status.HTTP_404_NOT_FOUND)
        else:
            serializer = FloorSerializer(data=request.data)

        if serializer.is_valid():
            floor = serializer.save()
            return Response(FloorSerializer(floor).data, status=status.HTTP_200_OK if vid else status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CreateOrUpdateLodgeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        vid = request.data.get('vid')

        if vid:
            try:
                lodge = Lodge.objects.get(vid=vid)
                serializer = LodgeSerializer(lodge, data=request.data, context={'request': request})
            except Lodge.DoesNotExist:
                return Response({"error": "Lodge with vid does not exist."}, status=status.HTTP_404_NOT_FOUND)
        else:
            serializer = LodgeSerializer(data=request.data, context={'request': request})

        if serializer.is_valid():
            lodge = serializer.save(user=request.user)
            return Response(LodgeSerializer(lodge).data, status=status.HTTP_200_OK if vid else status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)