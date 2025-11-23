from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout as auth_logout

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('daftar_mahasiswa')
        else:
            messages.error(request, 'Username atau password salah!')
    return render(request, 'accounts/login.html')

@login_required
def logout_view(request):
    if request.method == 'POST':
        auth_logout(request)
        return redirect('login')
    return render(request, 'accounts/logout.html')

