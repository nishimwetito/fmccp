from django.urls import path
from . import views
urlpatterns = [
    path('secretary_dashboard/', views.secretary_dashboard, name='secretary-dashboard'),
    
]