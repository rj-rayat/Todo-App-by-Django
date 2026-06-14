

from django.contrib import admin
from .models import Todo

# Register your models here.
class TaskAdmin(admin.ModelAdmin):
    list_display = ['task','isComplete','updated_at']
    search_fields  = ['task']

admin.site.register(Todo, TaskAdmin)