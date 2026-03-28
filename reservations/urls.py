from django.urls import path
from . import views

urlpatterns = [

    path('', views.reservation_list, name='reservation_list'),
    path('create/', views.create_reservation, name='reservation_create'),
    path('delete/<int:reservation_id>/', views.delete_reservation, name='delete_reservation'),
]