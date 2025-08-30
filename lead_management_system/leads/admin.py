# leads/admin.py
from django.contrib import admin
from .models import Lead, LeadNote,ActivityLog

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'company', 'status', 'created_at', 'assigned_to']
    list_filter = ['status', 'source', 'created_at', 'assigned_to']
    search_fields = ['name', 'email', 'company', 'phone']
    list_editable = ['status']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at', 'updated_at']

@admin.register(LeadNote)
class LeadNoteAdmin(admin.ModelAdmin):
    list_display = ['lead', 'user', 'created_at', 'short_note']
    list_filter = ['created_at', 'user']
    search_fields = ['note', 'lead__name', 'user__username']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at']
    
    def short_note(self, obj):
        return obj.note[:50] + '...' if len(obj.note) > 50 else obj.note
    short_note.short_description = 'Note Preview'

    
@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'action', 'lead', 'timestamp', 'short_description']
    list_filter = ['action', 'timestamp', 'user']
    search_fields = ['user__username', 'action', 'description', 'lead__name']
    date_hierarchy = 'timestamp'
    readonly_fields = ['timestamp']
    
    def short_description(self, obj):
        return obj.description[:50] + '...' if len(obj.description) > 50 else obj.description
    short_description.short_description = 'Description'