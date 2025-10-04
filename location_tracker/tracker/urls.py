from django.urls import path
from . import views

app_name = 'tracker'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('update_location/', views.update_location, name='update_location'),
    path('history/', views.location_history, name='history'),
]
