from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse


from .models import Job, Application, SavedJob


from .forms import JobForm


def home(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    return render(
        request,
        'home.html'
    )





def job_list(request):

    jobs = Job.objects.all().order_by(
        '-created_at'
    )

    return render(
        request,
        'jobs/job_list.html',
        {'jobs': jobs}
    )


@login_required
def create_job(request):

    if request.method == 'POST':

        form = JobForm(request.POST)

        if form.is_valid():

            job = form.save(
                commit=False
            )

            job.created_by = request.user

            job.save()

            return redirect(
                'job_list'
            )

    else:

        form = JobForm()

    return render(
        request,
        'jobs/create_job.html',
        {'form': form}
    )


def job_detail(request, pk):

    job = get_object_or_404(
        Job,
        id=pk
    )

    return render(
        request,
        'jobs/job_detail.html',
        {'job': job}
    )


@login_required
def apply_job(request, pk):

    job = get_object_or_404(
        Job,
        id=pk
    )

    Application.objects.get_or_create(
        job=job,
        applicant=request.user
    )

    return redirect(
        'job_detail',
        pk=pk
    )


@login_required
def ajax_apply_job(request, pk):

    job = Job.objects.get(id=pk)

    Application.objects.get_or_create(
        job=job,
        applicant=request.user
    )

    return JsonResponse({
        'status':'success',
        'message':'Application Submitted'
    })

@login_required
def save_job(request, pk):

    job = Job.objects.get(id=pk)

    SavedJob.objects.get_or_create(
        user=request.user,
        job=job
    )

    return JsonResponse({
        'status':'saved'
    })

from django.db.models import Q

def job_list(request):

    query = request.GET.get(
        'q'
    )

    jobs = Job.objects.all()

    if query:

        jobs = jobs.filter(

            Q(title__icontains=query) |

            Q(company__icontains=query) |

            Q(location__icontains=query)

        )

    return render(
        request,
        'jobs/job_list.html',
        {
            'jobs':jobs
        }
    )