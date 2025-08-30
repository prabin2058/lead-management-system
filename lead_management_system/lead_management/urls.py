"""
URL configuration for lead_management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.contrib.auth.views import LoginView

def root_redirect(request):
    """Redirect to dashboard if authenticated, otherwise to login"""
    if request.user.is_authenticated:
        return redirect('leads:dashboard')
    else:
        return redirect('accounts:login')

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Include accounts app urls
    path('accounts/', include('accounts.urls')),
    
    # Include Django's built-in auth URLs if accounts app doesn't handle them
    path('auth/', include('django.contrib.auth.urls')),
    
    # Include leads app urls
    path('leads/', include('leads.urls')),
    
    # Redirect root to dashboard if authenticated, otherwise to login
    path('', lambda request: redirect('leads:dashboard' if request.user.is_authenticated else 'accounts:login')),
]
