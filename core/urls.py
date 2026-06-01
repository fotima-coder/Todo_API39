from django.contrib import admin
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from main.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('token/', obtain_auth_token),
    path('tasks/', TasksAPIView.as_view()),
    path('register/', RegisterAPIView.as_view()),
    path('profile/', ProfileAPIView.as_view()),
]
