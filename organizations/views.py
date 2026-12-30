from django.shortcuts import render
from django.conf import settings
from django.http import FileResponse
from pathlib import Path

# Create your views here.
def organization_icon_view(request, filename):
    file_path = (Path(settings.MEDIA_ROOT) / "organizations" / filename)
    return FileResponse(open(file_path, "rb"))