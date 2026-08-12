from django.shortcuts import render, redirect
from django.contrib.auth import login

from .forms import RegisterForm
from .models import UserProfile
from django.contrib.auth.decorators import login_required


def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            role = form.cleaned_data['role']

            UserProfile.objects.create(
                user=user,
                role=role
            )

            return redirect('login')

    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )




from .forms import ProfileForm


from .models import UserProfile

@login_required
def dashboard(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user,
        defaults={'role': 'candidate'}
    )

    if profile.role == 'candidate':
        return render(
            request,
            'accounts/candidate_dashboard.html',
            {'profile': profile}
        )

    return render(
        request,
        'accounts/recruiter_dashboard.html',
        {'profile': profile}
    )

@login_required
def profile_update(request):

    profile = UserProfile.objects.get(
        user=request.user
    )

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:

        form = ProfileForm(
            instance=profile
        )

    return render(
        request,
        'accounts/profile_update.html',
        {'form':form}
    )

from jobs.models import Application
from jobs.models import SavedJob

@login_required
def dashboard(request):

    profile = UserProfile.objects.get(
        user=request.user
    )

    applied_jobs = Application.objects.filter(
        applicant=request.user
    ).count()

    saved_jobs = SavedJob.objects.filter(
        user=request.user
    ).count()

    context = {

        'profile':profile,

        'applied_jobs':applied_jobs,

        'saved_jobs':saved_jobs
    }

    if profile.role == 'candidate':

        return render(
            request,
            'accounts/candidate_dashboard.html',
            context
        )

    return render(
        request,
        'accounts/recruiter_dashboard.html',
        context
    )
