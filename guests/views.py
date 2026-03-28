from django.shortcuts import render, redirect
from django.http import HttpResponseForbidden
from users.models import CustomUser
from django.contrib.auth.decorators import login_required


@login_required
def guest_list(request):

    guests = CustomUser.objects.filter(role='guest')

    return render(request, 'guests/guest_list.html', {
        'guests': guests
    })


@login_required
def create_guest(request):

    if request.user.role == 'guest':
        return HttpResponseForbidden("Guests cannot create guests")

    if request.method == 'POST':

        CustomUser.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password'],
            phone=request.POST['phone'],
            role='guest'
        )

        return redirect('/guests')

    return render(request, 'guests/guest_create.html')