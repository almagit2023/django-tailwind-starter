from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path("", views.all_first, name = 'first/all_first.html'),
]
