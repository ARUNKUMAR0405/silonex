from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

from .forms import RegisterForm, JobForm, ApplicationForm, ProfileForm
from .models import Job, Profile, Application


def home(request):
    q = request.GET.get("q", "").strip()
    jobs = Job.objects.filter(is_open=True).select_related("client")

    if q:
        jobs = jobs.filter(
            Q(title__icontains=q) |
            Q(description__icontains=q) |
            Q(category__icontains=q)
        )

    return render(request, "home.html", {"jobs": jobs[:50], "q": q})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your Silonex account has been created.")
            return redirect("dashboard")
    else:
        form = RegisterForm()

    return render(request, "form.html", {
        "form": form,
        "heading": "Create your Silonex account",
        "button": "Register"
    })


@login_required
def dashboard(request):
    profile, _ = Profile.objects.get_or_create(
        user=request.user,
        defaults={"role": "freelancer"}
    )

    my_jobs = Job.objects.filter(client=request.user)
    applications = Application.objects.filter(
        freelancer=request.user
    ).select_related("job")

    received = Application.objects.filter(
        job__client=request.user
    ).select_related("job", "freelancer")

    return render(request, "dashboard.html", {
        "profile": profile,
        "my_jobs": my_jobs,
        "applications": applications,
        "received": received
    })


@login_required
def edit_profile(request):
    profile, _ = Profile.objects.get_or_create(
        user=request.user,
        defaults={"role": "freelancer"}
    )

    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)

        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect("dashboard")
    else:
        form = ProfileForm(instance=profile)

    return render(request, "profile_settings.html", {
        "form": form
    })


@login_required
def post_job(request):
    profile, _ = Profile.objects.get_or_create(
        user=request.user,
        defaults={"role": "freelancer"}
    )

    if profile.role != "client":
        messages.error(request, "Only client accounts can post projects.")
        return redirect("dashboard")

    form = JobForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        job = form.save(commit=False)
        job.client = request.user
        job.save()
        messages.success(request, "Project published.")
        return redirect("dashboard")

    return render(request, "form.html", {
        "form": form,
        "heading": "Post a project",
        "button": "Publish project"
    })


@login_required
def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk, is_open=True)

    profile, _ = Profile.objects.get_or_create(
        user=request.user,
        defaults={"role": "freelancer"}
    )

    applied = Application.objects.filter(
        job=job,
        freelancer=request.user
    ).exists()

    form = ApplicationForm(request.POST or None)

    if request.method == "POST":
        if profile.role != "freelancer":
            messages.error(request, "Only freelancer accounts can apply.")
        elif applied:
            messages.info(request, "You have already applied to this project.")
        elif form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.freelancer = request.user
            application.save()
            messages.success(request, "Your application has been sent.")
            return redirect("dashboard")

    return render(request, "job_detail.html", {
        "job": job,
        "form": form,
        "applied": applied
    })


def logout_view(request):
    from django.contrib.auth import logout

    if request.method == "POST":
        logout(request)

    return redirect("home")
