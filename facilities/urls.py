from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import FacilityViewSet, CreateFacilityView, FacilityListView

router = DefaultRouter()
router.register(r'facilities', FacilityViewSet, basename='facility')

urlpatterns = [
    path('create-facility', CreateFacilityView.as_view(), name='create-facility'),
    path('facilities', FacilityListView.as_view(), name='facility-list'),
] + router.urls 