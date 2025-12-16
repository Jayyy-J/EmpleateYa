from django.urls import path, include
from . import views

urlpatterns = [
    path('register/', views.employer_register, name='employer_register'),
    path('dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('vacancies/create/', views.create_vacancy, name='create_vacancy'),
    path('hire/<int:trabajador_id>/', views.hire_worker, name='hire_worker'),
    path('worker/profile/', views.worker_profile, name='worker_profile'),
    path('accounts/', include('django.contrib.auth.urls')),
]
