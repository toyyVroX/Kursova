from django.shortcuts import render, redirect
from django.http import HttpResponseForbidden
from .models import Room
from django.contrib.auth.decorators import login_required


@login_required
def room_list(request):

    rooms = Room.objects.all()

    return render(request, 'rooms/room_list.html', {
        'rooms': rooms
    })


@login_required
def create_room(request):

    if request.user.role == 'guest':
        return HttpResponseForbidden("Guests cannot create rooms")

    if request.method == 'POST':
        Room.objects.create(
            room_number=request.POST['room_number'],
            room_type=request.POST['room_type'],
            capacity=request.POST['capacity'],
            price_per_night=request.POST['price_per_night']
        )

        return redirect('/rooms')

    return render(request, 'rooms/room_form.html')