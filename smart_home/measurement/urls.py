from django.urls import path
from . import views

urlpatterns = [
    path('sensors/', views.SensorListView.as_view(), name='sensor-list'),
    path('sensors/<int:pk>/', views.SensorUpdateView.as_view(), name='sensor-update'),
    path('measurements/', views.MeasurementCreateView.as_view(), name='measurement-create'),
    path('sensors/<int:pk>/detail/', views.SensorDetailView.as_view(), name='sensor-detail'),
]