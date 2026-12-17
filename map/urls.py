from django.urls import path
from . import views

urlpatterns = [
    path("Map/", views.show_country, name="map"),
    path("Map/sight/<int:sight_id>", views.show_sight, name="sight")
]