from django.urls import path
from .views import CreateOrUpdateLodgeView, CreateOrUpdateFloorView, ReorderFloorsView, DeleteFloorView

urlpatterns = [
    path('create-or-update-lodge', CreateOrUpdateLodgeView.as_view(), name='create-or-update-lodge'),
    path('create-or-update-floor', CreateOrUpdateFloorView.as_view(), name='create-or-update-floor'),
    path('reorder-floors', ReorderFloorsView.as_view(), name='reorder-floors'),
    path('delete-floor', DeleteFloorView.as_view(), name='delete-floor'),
]