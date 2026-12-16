from django.contrib import admin
from .models import SiteProfile, Skill, Project, Experience, Education, Service, ContactMessage

@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Personal & hero details", {"fields": ("name", "role", "headline", "about", "profile_picture", "hero_background", "resume")}),
        ("Contact details", {"fields": ("email", "phone", "location")}),
        ("Social links", {"fields": ("github_url", "linkedin_url", "instagram_url", "website_url")}),
        ("Footer", {"fields": ("footer_text",)}),
    )
    def has_add_permission(self, request):
        return not SiteProfile.objects.exists()

class OrderedAdmin(admin.ModelAdmin):
    list_editable = ("sort_order",)
    ordering = ("sort_order",)

@admin.register(Skill)
class SkillAdmin(OrderedAdmin):
    list_display = ("name", "category", "proficiency", "sort_order")
    list_filter = ("category",)
    search_fields = ("name", "category")

@admin.register(Project)
class ProjectAdmin(OrderedAdmin):
    list_display = ("title", "featured", "sort_order", "created_at")
    list_filter = ("featured",)
    search_fields = ("title", "summary", "technologies")

@admin.register(Experience)
class ExperienceAdmin(OrderedAdmin):
    list_display = ("role", "organization", "start_date", "end_date", "sort_order")
    search_fields = ("role", "organization")

@admin.register(Education)
class EducationAdmin(OrderedAdmin):
    list_display = ("qualification", "institution", "start_year", "end_year", "sort_order")
    search_fields = ("qualification", "institution")

@admin.register(Service)
class ServiceAdmin(OrderedAdmin):
    list_display = ("title", "sort_order")
    search_fields = ("title",)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    list_editable = ("is_read",)
