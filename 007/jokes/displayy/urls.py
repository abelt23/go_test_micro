from django.urls import path
from . import views

urlpatterns = [
path('', views.joke1, name='joke'),  # Adjust the view name as needed
]
