from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required


@login_required
def dashboard(request):
    return render(request, 'admin/dashboard.html')


def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            messages.success(request, 'Login berhasil!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Username atau password salah!')
    
    return render(request, 'account/login.html')

def register(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']
        
        # Validasi password
        if password1 != password2:
            messages.error(request, 'Password tidak cocok!')
            return render(request, 'account/register.html')


        # Cek apakah username sudah ada
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username sudah digunakan!')
            return render(request, 'account/register.html')
        
        # Cek apakah email sudah ada
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email sudah terdaftar!')
            return render(request, 'account/register.html')
        
        # Buat user baru
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name
            )
            messages.success(request, 'Akun berhasil dibuat! Silakan login.')
            return redirect('login')
        except Exception as e:
            messages.error(request, 'Terjadi kesalahan saat membuat akun!')
    
    return render(request, 'account/register.html')


def logout(request):
    auth_logout(request)
    messages.success(request, 'Berhasil logout!')
    return redirect('login')
