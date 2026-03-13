from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/login/", auth_views.LoginView.as_view(
        template_name="registration/login.html",
    ), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(
        next_page="login",
    ), name="logout"),
    path("api/patients/", include("patients.urls")),
    path("registre/", include("registre.urls")),
    path("pacienti/", include("patients.urls_crud")),
    path("", RedirectView.as_view(url="/registre/bolnavi/", permanent=False)),
]
