from django.shortcuts import render
from django.http import HttpResponseRedirect
from tasks.models import Task
from django.views import View
from django.views.generic import ListView
from django.views.generic.edit import CreateView,UpdateView,DeleteView
from django.forms import ModelForm
from django.core.exceptions import ValidationError
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView
# BEFORE USING DATABASE
# tasks = []
completed_tasks = []
all_tasks = []

# def task_manager_view(request):
#     return render(request, 'tasks.html',{"tasks":tasks,"completed_tasks":completed_tasks})

# def all_tasks_view(request):
#     all_tasks = tasks + completed_tasks
#     return render(request, 'all_tasks.html',{"all_tasks":all_tasks})

# def add_task_view(request):
#     task_value = request.GET.get("task")
#     tasks.append(task_value)
#     return HttpResponseRedirect("/tasks")

# def delete_task_view(request,index):
#     del tasks[index-1]
#     return HttpResponseRedirect("/tasks")

# def complete_task_view(request,index):
#     completed_task =  tasks.pop(index-1)
#     completed_tasks.append(completed_task)
#     return HttpResponseRedirect("/tasks")


# AFTER USING DATABASE
def task_manager_view(request):
    tasks = Task.objects.filter(delete=False)
    search_query = request.GET.get("search")
    if search_query:
        tasks = tasks.filter(title__icontains=search_query)
    return render(request, 'tasks.html',{"tasks":tasks})

def add_task_view(request):
    task_value = request.GET.get("task")
    Task(title=task_value).save()
    return HttpResponseRedirect("/tasks")

def delete_task_view(request,index):
    Task.objects.filter(id=index).update(delete=True)
    return HttpResponseRedirect("/tasks")

# Class based view 
class TaskView(View):
    def get(self,request):
        tasks = Task.objects.filter(delete=False)
        search_query = request.GET.get("search")
        if search_query:
            tasks = tasks.filter(title__icontains=search_query)
        return render(request, 'tasks.html',{"tasks":tasks})

    def post(self,request):
        pass

class CreateTaskView(View):
    def get(self,request):
        return render(request, 'task_create.html')
    
    def post(self,request):
        task_value = request.POST.get("task") # get data from form POST request
        Task(title=task_value).save()
        return HttpResponseRedirect("/tasks")

# Generic class based view

class TaskCreateForm(ModelForm):

    def clean_title(self):
        title = self.cleaned_data["title"]
        if len(title) < 5:
            raise ValidationError("Title must be at least 5 characters long")
        return title.upper()
    class Meta:
        model = Task
        fields = ["title","description","completed"]

class GenericTaskView(ListView, LoginRequiredMixin):
    # model = Task
    queryset = Task.objects.filter(delete=False)
    template_name = "tasks.html"
    context_object_name = "tasks"
    paginate_by = 5

    def get_queryset(self):
        tasks = Task.objects.filter(delete=False,user=self.request.user)
        search_query = self.request.GET.get("search")
        if search_query:
            tasks = tasks.filter(title__icontains=search_query)
        return tasks
    
class GenericCreateTaskView(LoginRequiredMixin, CreateView):
    # model = Task
    # fields = ("title","description","completed")
    form_class = TaskCreateForm
    template_name = "task_create.html"
    success_url = "/tasks"

    def form_valid(self, form):
        """If the form is valid, save the associated model."""
        self.object = form.save()
        self.object.user = self.request.user
        self.object.save()
        return HttpResponseRedirect(self.get_success_url())

class GenericTaskUpdateView(UpdateView):
    model = Task
    form_class = TaskCreateForm
    template_name = "task_update.html"
    success_url = "/tasks"

class GenericTaskDeleteView(DeleteView):
    model = Task
    template_name = "task_delete.html"
    success_url = "/tasks"
    
    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        self.object.delete_field = True
        self.object.save()
        return HttpResponseRedirect(self.get_success_url())

class GenericTaskDetailView(DetailView):
    model = Task
    template_name = "task_detail.html"
    
class UserLoginView(LoginView):
    template_name = "login.html"
    
class UserCreateView(CreateView):
    form_class = UserCreationForm
    template_name = "signup.html"
    success_url = "/login"

