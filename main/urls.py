from django.urls import path
from .views import home, brands, cars

urlpatterns = [
    path('', home, name='home'),
    path('brand/<int:brand_id>/', brands, name='brand'),
    path('car/<int:car_id>/', cars, name='car')
]