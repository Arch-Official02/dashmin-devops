from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('index/', views.index, name='index'),
    path('typography/', views.typography, name='typography'),
    path('signin/', views.signin, name='signin'),
    path('signup/', views.signup, name='signup'),
    path('element/', views.element, name='element'),
    path('table/', views.table, name='table'),
    path('form/', views.form, name='form'),
    path('widget/', views.widget, name='widget'),
    path('404/', views.error_404, name='404'),
    path('blank/', views.blank, name='blank'),
    path('chart/', views.chart, name='chart'),
    path('button/', views.button, name='button'),



]