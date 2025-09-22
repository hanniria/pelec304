from django.urls import path
from . import views

urlpatterns = [
    # path('accounts/', views.show_accounts, name='show_accounts'),
    path('base/', views.base, name='base'),

    path('mothers/', views.show_mothers, name='show_mothers'),
    path('fathers/', views.show_fathers, name='show_fathers'),
    path('guardians/', views.show_guardians, name='show_guardians'),
    path('advisers/', views.show_advisers, name='show_advisers'),
    path('sub-teachers/', views.show_sub_teachers, name='show_sub_teachers'),
]
