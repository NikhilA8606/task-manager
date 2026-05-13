"""
URL configuration for task_manager project.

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
from tasks.views import GenericTaskView, GenericCreateTaskView, add_task_view, GenericTaskDeleteView, \
    GenericTaskUpdateView, UserCreateView, UserLoginView, GenericTaskDetailView, \
    GenericCompletedTaskView,GenericCompleteTaskView,GenericAllTaskView
from django.contrib.auth.views import LogoutView


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('tasks', task_manager_view),
    path('add-task',add_task_view),
    path('create-task',GenericCreateTaskView.as_view()),
    path('update-task/<int:pk>', GenericTaskUpdateView.as_view()),
    path('delete-task/<int:pk>', GenericTaskDeleteView.as_view()),
    path('task-detail/<int:pk>', GenericTaskDetailView.as_view()),
    path('signup', UserCreateView.as_view()),
    path('login', UserLoginView.as_view()),
    path('logout', LogoutView.as_view()),
    path('complete-task/<int:pk>', GenericCompleteTaskView.as_view()),
    path('completed-tasks', GenericCompletedTaskView.as_view()),
    path("all-tasks",GenericAllTaskView.as_view()),
    path('tasks', GenericTaskView.as_view())
]
