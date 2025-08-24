from django.urls import path
from .views import addtask, taskList, mark_completed, edit_task, delete_task, login_view, logout_view
urlpatterns = [
    path('', login_view, name='login'),
    path('add-task/', addtask, name='create'),
    path('list/', taskList, name='list'),
    path('tasks/complete/<int:pk>/', mark_completed, name='mark-completed'),
    path('tasks/<int:pk>/edit/', edit_task, name='task-edit'),
    path('tasks/<int:pk>/delete/', delete_task, name='task-delete'),
    path('logout/', logout_view, name="logout")

]