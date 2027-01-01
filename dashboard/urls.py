from django.urls import path
from .views import dashboard_view, shifts_view, salary_view, menu_view

urlpatterns = [
    path('dashboard/', dashboard_view, name='dashboard'),
    path('shifts/', shifts_view, name='shifts'),
    path('salary/', salary_view, name='salary'),
    path('menu/', menu_view, name='menu'),
]