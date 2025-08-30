from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import ContactSubmission

# Register your models here.

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ('email', 'subject', 'short_message', 'created_at', 'status_badge')
    list_filter = ('is_read', 'is_responded', 'created_at')
    search_fields = ('email', 'subject', 'message')
    readonly_fields = ('email', 'subject', 'message', 'created_at')
    list_per_page = 20
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('email', 'subject', 'message')
        }),
        ('Status', {
            'fields': ('is_read', 'is_responded'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['mark_as_read', 'mark_as_unread', 'mark_as_responded', 'mark_as_not_responded']
    
    def short_message(self, obj):
        return obj.get_short_message()
    short_message.short_description = 'Message Preview'
    
    def status_badge(self, obj):
        if obj.is_responded:
            return format_html('<span style="background-color: #28a745; color: white; padding: 2px 8px; border-radius: 12px; font-size: 11px;">Responded</span>')
        elif obj.is_read:
            return format_html('<span style="background-color: #ffc107; color: black; padding: 2px 8px; border-radius: 12px; font-size: 11px;">Read</span>')
        else:
            return format_html('<span style="background-color: #dc3545; color: white; padding: 2px 8px; border-radius: 12px; font-size: 11px;">New</span>')
    status_badge.short_description = 'Status'
    
    def mark_as_read(self, request, queryset):
        updated = queryset.update(is_read=True)
        self.message_user(request, f'{updated} contact submission(s) marked as read.')
    mark_as_read.short_description = "Mark selected submissions as read"
    
    def mark_as_unread(self, request, queryset):
        updated = queryset.update(is_read=False)
        self.message_user(request, f'{updated} contact submission(s) marked as unread.')
    mark_as_unread.short_description = "Mark selected submissions as unread"
    
    def mark_as_responded(self, request, queryset):
        updated = queryset.update(is_responded=True)
        self.message_user(request, f'{updated} contact submission(s) marked as responded.')
    mark_as_responded.short_description = "Mark selected submissions as responded"
    
    def mark_as_not_responded(self, request, queryset):
        updated = queryset.update(is_responded=False)
        self.message_user(request, f'{updated} contact submission(s) marked as not responded.')
    mark_as_not_responded.short_description = "Mark selected submissions as not responded"
    
    def has_add_permission(self, request):
        return False  # Prevent manual creation of contact submissions
    
    def get_queryset(self, request):
        return super().get_queryset(request).order_by('-created_at')
