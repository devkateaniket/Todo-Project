from django.contrib import admin
from django.urls import path
from .import views
urlpatterns = [
    path('AddTasks/',views.AddTasks,name='AddTasks'),
    path('mark_as_done/<int:pk>/',views.MarkAsDone,name='MarkAsDone'),
    # markasundone
    path('mark_as_undone/<int:pk>/',views.MarkAsUndone,name='MarkAsUndone'),

    # edit task
    path('edit_task/<int:pk>/',views.EditTask,name='EditTask'),

    # delete task
    path('delete_task/<int:pk>/',views.DeleteTask,name='DeleteTask'),
]