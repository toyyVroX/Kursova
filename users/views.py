from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout


def login_view(request):

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            if user.role == 'admin':
                return redirect('/admin')

            if user.role == 'staff':
                return redirect('/rooms')

            if user.role == 'guest':
                return redirect('/reservations')

    return render(request, 'users/login.html')


def logout_view(request):
    logout(request)
    return redirect('/login/')