from django.urls import path
from . import views


urlpatterns = [
    path('registration/', views.course, name='registration'),
]