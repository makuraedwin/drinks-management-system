from django.contrib import admin
from django.urls import path, include
from landing import views as landing_views

urlpatterns = [
    path('', landing_views.home, name='home'),  # 👈 DEFAULT LANDING PAGE
    path('admin/', admin.site.urls),
    path('reports/', include('reports.urls')),
    path('employee/', include('employee.urls')),

]