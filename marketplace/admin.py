from django.contrib import admin
from .models import Profile, Job, Application

admin.site.register(Profile)

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "client", "category", "budget", "is_open", "created_at")
    list_filter = ("category", "is_open")
    search_fields = ("title", "description", "client__username")

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("job", "freelancer", "created_at")