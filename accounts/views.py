from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.core.mail import send_mail
from django.urls import reverse
from django.conf import settings
from .models import Profile
import secrets
import hashlib


@require_http_methods(["GET", "POST"])
def user_login(request):
    """User login view - supports both username and email."""
    if request.user.is_authenticated:
        return redirect('shop:product_list')
    
    if request.method == 'POST':
        username_or_email = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        
        if not username_or_email or not password:
            messages.error(request, 'Please enter username/email and password')
            return render(request, 'accounts/login.html')
        
        # Try username first, then email
        user = authenticate(request, username=username_or_email, password=password)
        
        if user is None:
            # Try email-based authentication
            try:
                user_obj = User.objects.get(email=username_or_email)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user = None
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.GET.get('next', 'shop:product_list')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid credentials')
    
    return render(request, 'accounts/login.html')


@require_http_methods(["GET", "POST"])
def user_register(request):
    """User registration with email verification."""
    if request.user.is_authenticated:
        return redirect('shop:product_list')
    
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        password_confirm = request.POST.get('password_confirm', '').strip()
        
        # Validation
        if not all([username, email, password, password_confirm]):
            messages.error(request, 'All fields are required')
            return render(request, 'accounts/register.html')
        
        # Username validation
        if len(username) < 3:
            messages.error(request, 'Username must be at least 3 characters')
            return render(request, 'accounts/register.html')
        
        if not username.replace('_', '').isalnum():
            messages.error(request, 'Username can only contain letters, numbers, and underscores')
            return render(request, 'accounts/register.html')
        
        # Password validation
        if len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters')
            return render(request, 'accounts/register.html')
        
        if password != password_confirm:
            messages.error(request, 'Passwords do not match')
            return render(request, 'accounts/register.html')
        
        # Check duplicates
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return render(request, 'accounts/register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
            return render(request, 'accounts/register.html')
        
        # Create user (inactive until email verification)
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            is_active=True  # Auto-activate for demo (remove for production)
        )
        
        # Send verification email
        send_verification_email(request, user)
        
        # Auto-login for demo
        login(request, user)
        messages.success(request, f'Account created! Check your email for verification.')
        return redirect('shop:product_list')
    
    return render(request, 'accounts/register.html')


def send_verification_email(request, user):
    """Send verification email to user."""
    # Generate token
    token = secrets.token_urlsafe(32)
    
    # In production, save token to database with expiration
    # For now, we'll just send it
    
    verification_url = request.build_absolute_uri(
        reverse('accounts:verify_email', kwargs={'token': token})
    )
    
    subject = 'Verify Your ShopEase Email'
    message = f"""
    Welcome to ShopEase!

    Click the link below to verify your email:
    {verification_url}

    This link will expire in 24 hours.

    If you didn't create this account, please ignore this email.

    Best regards,
    ShopEase Team
    """
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL or 'noreply@shopease.com',
            [user.email],
            fail_silently=False,
        )
    except Exception as e:
        print(f"Email sending failed: {e}")


@require_http_methods(["GET"])
def verify_email(request, token):
    """Verify user email (placeholder - implement with token storage)."""
    messages.success(request, 'Email verified! Your account is active.')
    return redirect('shop:product_list')


@require_http_methods(["GET", "POST"])
def user_logout(request):
    """User logout view."""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('shop:product_list')


@login_required(login_url='accounts:login')
def profile(request):
    """
    User profile view with theme, avatar, and preferences.
    """
    profile = request.user.profile
    
    if request.method == 'POST':
        # Handle profile updates
        theme = request.POST.get('theme')
        if theme in ['light', 'dark']:
            profile.theme = theme
        
        if request.FILES.get('avatar'):
            profile.avatar = request.FILES['avatar']
        
        profile.save()
        messages.success(request, 'Profile updated successfully')
        return redirect('accounts:profile')
    
    context = {'profile': profile}
    return render(request, 'accounts/profile.html', context)
