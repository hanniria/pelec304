from django.urls import path
from . import views


urlpatterns = [
    path('students/', views.course, name='students'),
]