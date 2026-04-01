from django.urls import path
from .views import student_full_profile

urlpatterns = [
    path('profile/<str:student_id>/', student_full_profile, name='student-full-profile'),
]