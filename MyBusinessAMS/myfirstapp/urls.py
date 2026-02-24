"""MyBusinessAMS URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('ams', views.ams, name='ams'),
    path('video_feed', views.video_feed, name='video_feed'),
    # path('attendance/', views.attendance, name='attendance'),
    # path('recognition', views.recognition, name='recognition'),
    path("enroll", views.enroll, name='enroll_emp'),
    path("face_detection", views.face_detection, name='face_detection'),
    path("log_data", views.log_data, name='log_data'),
    path("gen_report", views.gen_report, name='gen_report'),
    path("get_report", views.get_report, name='get_report'),
    path("get_dept_report", views.get_dept_report, name='get_dept_report'),
    path("auto_out", views.auto_out, name='auto_out'),
    path("gen_report_form", views.gen_report_form, name='gen_report_form'),
    path("duration_report", views.duration_report, name='duration_report'),
    path("duration_report1", views.duration_report1, name='duration_report1'),
    path("duration_report2", views.duration_report2, name='duration_report2'),
    path("payroll_calculator", views.payroll_calculator, name='payroll_calculator'),
]
