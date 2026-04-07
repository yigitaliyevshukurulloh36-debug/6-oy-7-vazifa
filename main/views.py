from django.shortcuts import render, get_object_or_404
from .models import Brand, Car

def home(request):
    brands = Brand.objects.all()
    cars = Car.objects.all()

    context = {
        'brands': brands,
        'cars': cars
    }

    return render(request, 'main/home.html', context)

def brands(request, brand_id: int):
    brand = get_object_or_404(Brand, id=brand_id)
    cars = Car.objects.filter(brand=brand)

    context = {
        'brand': brand,
        'cars': cars,
    }

    return render(request, 'main/brand.html', context)

def cars(request, car_id:int):
    car = get_object_or_404(Car, id=car_id)

    context = {
        'car': car,
    }

    return render(request, 'main/car.html', context)