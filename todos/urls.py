from django.urls import path
from . import views

urlpatterns = [
    # Add task router
    path('addTask/', views.addTask, name='addTask'),
    # Mark as done url
    path('mark-as-done/<int:pk>', views.mark_as_done, name='mark-as-done'),
    # Mark as undone url
    path('mark-as-undone/<int:pk>', views.mark_as_undone, name='mark-as-undone'),

    #edit url
    path('edit-task/<int:pk>', views.editTask, name='edit-task'),

    #Delete Url
    path('delete-task/<int:pk>', views.deleteTask, name='delete-task')

]