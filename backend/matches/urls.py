from django.urls import path
from .views import get_matches

urlpatterns = [
    path('', get_matches),
]