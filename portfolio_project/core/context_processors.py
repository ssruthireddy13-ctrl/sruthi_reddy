from .models import SiteProfile
def site_content(request):
    return {"site_profile": SiteProfile.objects.first()}
