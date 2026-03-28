from django.urls import path
from . import views

urlpatterns = [

    path('', views.guest_list, name='guest_list'),
    path('create/', views.create_guest, name='guest_create'),

]