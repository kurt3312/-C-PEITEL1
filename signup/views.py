from django.shortcuts import render, redirect
from .models import UserProfile
from .forms import UserProfileForm

def register(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = UserProfileForm()
    return render(request, 'signup/register.html', {'form': form})

def success(request):
    return render(request, 'signup/success.html')