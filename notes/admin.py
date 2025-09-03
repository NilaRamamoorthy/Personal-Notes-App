from django.contrib import admin
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'id', 'short_content')  # ✅ owner is shown
    list_filter = ('owner',)
    search_fields = ('title', 'content', 'owner__username')
    readonly_fields = ('owner',)

    def short_content(self, obj):
        return (obj.content[:50] + '...') if len(obj.content) > 50 else obj.content
    short_content.short_description = 'Preview'

    def save_model(self, request, obj, form, change):
        if not obj.pk:  # If creating a new note
            obj.owner = request.user
        super().save_model(request, obj, form, change)

from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'avatar')
