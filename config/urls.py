from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from spaces import views


urlpatterns = [
    path("", views.room_list, name="room_list"),
    path("rooms/<str:code>/", views.room_detail, name="room_detail"),
    path("floors/<slug:code>/", views.floor_plan, name="floor_plan"),
    path("register/", views.register, name="register"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="account_form.html",
            extra_context={"title": "登入"},
        ),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("admin/", admin.site.urls),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)