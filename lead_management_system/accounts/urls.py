# accounts/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = "accounts"

urlpatterns = [
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="accounts/login.html",
            redirect_authenticated_user=True,
            next_page='leads:dashboard'
        ),
        name="login",
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(
            next_page='accounts:login',  # Explicitly set next_page
            template_name='accounts/logout.html'  # Optional: custom template
        ),
        name="logout"
    ),
    path("register/", views.register, name="register"),
    path("profile/", views.profile, name="profile"),
]