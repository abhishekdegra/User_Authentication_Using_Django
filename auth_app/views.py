from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import CustomUserCreationForm, CustomAuthenticationForm
import random
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from blog.models import Post # Post model ko yahan import karna zaroori hai

def home_view(request):
    posts = Post.objects.all().order_by('-published_date')
    return render(request, 'home.html', {'posts': posts})

def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = CustomAuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')

def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        
        user_otp = request.POST.get('otp')
        session_otp = request.session.get('otp')

        if user_otp and session_otp and user_otp == session_otp:
            if form.is_valid():
                user = form.save()
                login(request, user)
                del request.session['otp']
                return redirect('login')
            else:
                return render(request, 'signup.html', {'form': form, 'error': 'Please correct the errors below.'})
        else:
            return render(request, 'signup.html', {'form': form, 'error': 'Invalid OTP. Please try again.'})
    else:
        form = CustomUserCreationForm()
    return render(request, 'signup.html', {'form': form})

def send_otp_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            otp = str(random.randint(100000, 999999))
            request.session['otp'] = otp
            request.session.set_expiry(300) # 5 minutes
            
            subject = 'Your OTP for Account Verification'
            message = f'Your OTP is: {otp}'
            from_email = settings.EMAIL_HOST_USER
            
            send_mail(subject, message, from_email, [email])
            
            return JsonResponse({'status': 'success', 'message': 'OTP sent successfully!'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request.'})