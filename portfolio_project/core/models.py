from django.db import models

class SiteProfile(models.Model):
    name = models.CharField(max_length=120, default="Your Name")
    role = models.CharField(max_length=180, default="Your Professional Title")
    headline = models.CharField(max_length=220, default="Building useful digital experiences.")
    about = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to="profile/", blank=True, null=True)
    hero_background = models.ImageField(upload_to="profile/", blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    location = models.CharField(max_length=120, blank=True)
    resume = models.FileField(upload_to="documents/", blank=True, null=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)
    footer_text = models.CharField(max_length=220, blank=True, default="Thanks for visiting my portfolio.")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site profile"
        verbose_name_plural = "Site profile"

    def __str__(self):
        return self.name

class Skill(models.Model):
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, blank=True, help_text="Example: Backend, Frontend, Tools")
    proficiency = models.PositiveSmallIntegerField(default=75, help_text="Enter a value from 1 to 100.")
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return self.name
    class Meta: ordering = ["sort_order", "name"]

class Project(models.Model):
    title = models.CharField(max_length=140)
    summary = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    technologies = models.CharField(max_length=250, blank=True, help_text="Separate technologies with commas.")
    project_url = models.URLField(blank=True)
    source_url = models.URLField(blank=True)
    featured = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateField(blank=True, null=True)
    def __str__(self): return self.title
    class Meta: ordering = ["sort_order", "-id"]

class Experience(models.Model):
    role = models.CharField(max_length=140)
    organization = models.CharField(max_length=140)
    description = models.TextField(blank=True)
    start_date = models.CharField(max_length=30, blank=True, help_text="Example: Jan 2024")
    end_date = models.CharField(max_length=30, blank=True, help_text="Example: Present")
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return f"{self.role} — {self.organization}"
    class Meta: ordering = ["sort_order", "-id"]

class Education(models.Model):
    qualification = models.CharField(max_length=140)
    institution = models.CharField(max_length=160)
    details = models.TextField(blank=True)
    start_year = models.CharField(max_length=20, blank=True)
    end_year = models.CharField(max_length=20, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return f"{self.qualification} — {self.institution}"
    class Meta: ordering = ["sort_order", "-id"]

class Service(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    icon_class = models.CharField(max_length=80, blank=True, default="bi bi-code-slash", help_text="Bootstrap Icons class, e.g. bi bi-code-slash")
    sort_order = models.PositiveIntegerField(default=0)
    def __str__(self): return self.title
    class Meta: ordering = ["sort_order", "title"]

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    def __str__(self): return f"{self.name} — {self.created_at:%Y-%m-%d}"
    class Meta: ordering = ["-created_at"]
