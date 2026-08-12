from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path(
        'jobs/',
        job_list,
        name='job_list'
    ),

    path(
        'jobs/create/',
        create_job,
        name='create_job'
    ),

    path(
        'jobs/<int:pk>/',
        job_detail,
        name='job_detail'
    ),

    path(
        'jobs/<int:pk>/apply/',
        apply_job,
        name='apply_job'
    ),
    path(
    'jobs/<int:pk>/ajax-apply/',
    ajax_apply_job,
    name='ajax_apply_job'
),

path(
    'jobs/<int:pk>/save/',
    save_job,
    name='save_job'
),
]