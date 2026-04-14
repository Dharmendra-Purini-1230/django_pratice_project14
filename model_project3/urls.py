"""
URL configuration for model_project3 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from app.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('insert_emp/',insert_emp,name='insert_emp'),
    path('empdeptjoin/',empdeptjoin,name = 'empdeptjoin'),
    path('empself/',empself,name = 'empself'),
    path('emp_dept_mgr/',emp_dept_mgr,name = 'emp_dept_mgr'),
    path('depttoemp/',depttoemp,name = 'depttoemp'),
    path('emp_f_clause/',emp_f_clause,name='emp_f_clause'),
]
