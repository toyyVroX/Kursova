from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', include('users.urls')),   # login page

    path('rooms/', include('rooms.urls')),
    path('guests/', include('guests.urls')),
    path('reservations/', include('reservations.urls')),

]