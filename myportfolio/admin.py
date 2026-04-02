from django.contrib import admin
from .models import Skill, Project, Education, ContactMessage, SocialLink

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'level', 'order')
    list_editable = ('order',)
    list_filter = ('category', 'level')
    search_fields = ('name',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'technologies', 'created_date', 'order')
    list_editable = ('order',)
    search_fields = ('title', 'technologies')
    list_filter = ('created_date',)

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('institution', 'degree', 'start_year', 'end_year', 'order')
    list_editable = ('order',)
    search_fields = ('institution', 'degree')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_editable = ('is_read',)
    search_fields = ('name', 'email', 'subject')
    list_filter = ('is_read', 'created_at')

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('platform', 'url', 'icon', 'order')
    list_editable = ('order',)