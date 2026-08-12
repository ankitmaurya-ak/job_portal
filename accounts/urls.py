from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register, name='register'),
     path(
        'dashboard/',
        dashboard,
        name='dashboard'
    ),

    path(
        'profile/',
        profile_update,
        name='profile'
    ),
]




