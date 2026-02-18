from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name='home'),
    path('servise-by-category/<int:category_id>/', service_by_category, name='by_category'),
    path('servise-by-mechanic/<int:mechanic_id>/', servise_by_mechanic, name='by_mechanic'),
    path('servise-detail/<int:pk>/', servise_detail, name='detail'),
]

