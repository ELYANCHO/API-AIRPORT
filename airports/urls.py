from django.urls import path
from . import views

urlpatterns = [
    path("", views.airport_distance, name="airport_distance"),
]
