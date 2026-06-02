from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='employee_dashboard'),
    path('sales/', views.add_sale, name='add_sale'),
    path('usage/', views.add_usage, name='add_usage'),
    path('history/', views.history, name='history'),
]