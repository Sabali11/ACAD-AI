from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_student, name='register'),
    path('login/', views.login_student, name='login'),
    path('profile/', views.profile, name='profile'),
]
