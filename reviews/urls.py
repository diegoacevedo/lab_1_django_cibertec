from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('list_review/', views.list_review, name='list_review'),
    path('add_review/', views.add_review, name='add_review')
]
