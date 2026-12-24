from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile, Job, Application


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=Profile.ROLE_CHOICES)
    skills = forms.CharField(required=False, max_length=500)
    bio = forms.CharField(required=False, widget=forms.Textarea(attrs={"rows": 3}))

    class Meta:
        model = User
        fields = ("username", "email", "role", "skills", "bio", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]

        if commit:
            user.save()
            Profile.objects.create(
                user=user,
                role=self.cleaned_data["role"],
                skills=self.cleaned_data["skills"],
                bio=self.cleaned_data["bio"]
            )

        return user


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = (
            "profile_photo",
            "location",
            "skills",
            "bio",
            "portfolio_link",
            "github_link",
            "linkedin_link",
            "role",
        )
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 4}),
        }


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ("title", "category", "budget", "description")
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ("message",)
        widgets = {
            "message": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Introduce yourself and explain why you fit this project."
            })
        }
