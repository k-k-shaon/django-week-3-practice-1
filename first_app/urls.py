from django.urls import path
from . import views
urlpatterns = [
    path('', views.home),
    path('install', views.install),
    path('filtering/', views.filtering),
]
