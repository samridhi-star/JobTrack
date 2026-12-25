from django.contrib import admin

# Register your models here.
from .models import Application
@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('company', 'role', 'status','applied_date')
    search_fields = ('company', 'role')
    list_filter = ('status',)
    ordering = ('-applied_date',)