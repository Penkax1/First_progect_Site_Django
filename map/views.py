from django.shortcuts import render, get_object_or_404
from .models import Country, City, Sight


# Create your views here.
def show_country(request):
    country = Country.objects.all()
    cities = City.objects.all()
    data = {
        "cont": country,
        "cit": cities
    }
    return render(request, "map/world_map.html", context=data)

def show_sight(request, sight_id):
    sight = Sight.objects.all()
    cities = get_object_or_404(City, pk=sight_id)
    data = {
        "sight": sight,
        "cities": cities
    }
    return render(request, "map/sight.html", data)