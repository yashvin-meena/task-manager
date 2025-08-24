from django.shortcuts import render, redirect
from .forms import TaskForm, LoginForm
from .models import Task
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.contrib.auth import login as auth_login, authenticate, logout
from django.contrib.auth.decorators import login_required

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth_login(request, user)
                messages.success(request, 'Logged in successfully')
                return redirect('list')
            else:
                form.add_error(None, "Invalid username or password")
    else:
        form = LoginForm()

    return render(request, 'tasks/login.html', {'form': form})

@login_required
def addtask(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, "✅ Task added successfully!")
            return redirect('list')
    else:
        form = TaskForm()
    
    return render(request, 'tasks/add.html', {"form": form})

@login_required
def taskList(request):
    status = request.GET.get('status')
    tasks = Task.objects.filter(user=request.user)

    if status:
        tasks = tasks.filter(status=status)
    context = {
        "tasks": tasks,
        "username": request.user
    }
    return render(request, 'tasks/list.html', context)
@login_required
def mark_completed(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.status = 2
    task.save()
    return redirect('list')
@login_required
def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, "✏️ Task updated successfully!")
            return redirect('list')
    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/edit.html', {"form": form, "task": task})
@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    messages.error(request, "🗑️ Task deleted successfully!")
    return redirect('list')
@login_required
def logout_view(request):
    user = request.user
    logout(request)
    return redirect('login')