"""
URL configuration for ridesync project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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

from ridesyncApp.views import AddBus, Complaint, EditBus, LoginPage, ManageBus, RemoveUser, Replay, ViewFeedback, home

urlpatterns = [
    path('LoginPage', LoginPage.as_view(), name="LoginPage"),
    path('ManageBus',ManageBus.as_view(), name="ManageBus"),
    path('AddBus',AddBus.as_view(), name="AddBus"),
    path('EditBus',EditBus.as_view(), name="EditBus"),
    path('Complaint',Complaint.as_view(), name="Complaint"),
    path('ViewFeedback',ViewFeedback.as_view(), name="ViewFeedback"),
    path('RemoveUser',RemoveUser.as_view(), name="RemoveUser"),
    path('home',home.as_view(), name="home"),
    path('Replay/<int:id>',Replay.as_view(), name="Replay"),


]
