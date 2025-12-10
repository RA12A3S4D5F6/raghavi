
# Create your views here.
# users/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login') # Redirects to the login page after successful registration
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})