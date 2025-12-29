from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'students/login.html', {'error': 'Invalid credentials or not a staff account.'})
    return render(request, 'students/login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')
