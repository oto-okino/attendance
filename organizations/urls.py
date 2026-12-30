from django.urls import path
from .views import organization_icon_view

# urls.py

urlpatterns = [
    path("<str:filename>", organization_icon_view, name="organization_icon"),
]