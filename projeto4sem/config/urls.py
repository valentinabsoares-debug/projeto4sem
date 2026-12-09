from django.contrib import admin
from django.urls import path, include
from boardgames.api import events_api
from django.contrib.auth import views as auth_views
urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("api/eventos/", events_api, name="events_api"),
    path("", include("boardgames.urls")),
]
