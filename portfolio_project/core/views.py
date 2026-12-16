from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from .models import SiteProfile, Skill, Project, Experience, Education, Service, ContactMessage

def home(request):
    context = {
        "skills": Skill.objects.all(),
        "projects": Project.objects.filter(featured=True),
        "experiences": Experience.objects.all(),
        "education": Education.objects.all(),
        "services": Service.objects.all(),
    }
    return render(request, "core/home.html", context)

@require_POST
def contact(request):
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()
    subject = request.POST.get("subject", "").strip()
    message = request.POST.get("message", "").strip()
    if name and email and message:
        ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
        messages.success(request, "Thank you! Your message has been sent.")
    else:
        messages.error(request, "Please complete your name, email and message.")
    return redirect("home")
