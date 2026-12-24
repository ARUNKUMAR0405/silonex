from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("settings/", views.edit_profile, name="profile_settings"),
    path("post-job/", views.post_job, name="post_job"),
    path("job/<int:pk>/", views.job_detail, name="job_detail"),
]
