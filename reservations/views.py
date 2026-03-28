from datetime import datetime
from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Reservation
from rooms.models import Room
from users.models import CustomUser
from django.contrib.auth.decorators import login_required

@login_required
def reservation_list(request):

    if request.user.role == 'guest':
        reservations = Reservation.objects.filter(guest=request.user)
    else:
        reservations = Reservation.objects.all()

    return render(request, 'reservations/reservation_list.html', {
        'reservations': reservations
    })


@login_required
def create_reservation(request):

    if request.user.role == 'guest':
        return HttpResponseForbidden("Guests cannot create reservations")
    
    rooms = Room.objects.all()
    guests = CustomUser.objects.filter(role='guest')

    if request.method == 'POST':

        room_id = request.POST['room']
        guest_id = request.POST['guest']

        check_in = datetime.strptime(request.POST['check_in'], "%Y-%m-%d").date()
        check_out = datetime.strptime(request.POST['check_out'], "%Y-%m-%d").date()

        conflict = Reservation.objects.filter(
            room_id=room_id,
            check_in_date__lt=check_out,
            check_out_date__gt=check_in
        ).exists()

        if conflict:
            messages.error(request, "This room is already booked for these dates.")
            return redirect('/reservations/create/')

        Reservation.objects.create(
            room_id=room_id,
            guest_id=guest_id,
            check_in_date=check_in,
            check_out_date=check_out
        )

        return redirect('/reservations')

    return render(request, 'reservations/reservation_form.html', {
        'rooms': rooms,
        'guests': guests
    })

@login_required
def delete_reservation(request, reservation_id):

    # guest не може видаляти
    if request.user.role == 'guest':
        return HttpResponseForbidden("Guests cannot delete reservations")

    reservation = Reservation.objects.get(id=reservation_id)

    reservation.delete()

    return redirect('/reservations')