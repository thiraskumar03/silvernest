from django.urls import path
from django.urls import path
from django.views.generic import TemplateView
from .views import (
    register_oldage_view, register_donor_view, login_donor_view, login_oldage_view, donor_dashboard_view, oldage_dashboard_view, logout_view
)

urlpatterns = [
    path('', TemplateView.as_view(template_name='welcome.html'), name='welcome'),
    path('register/', TemplateView.as_view(template_name='register_choice.html'), name='register'),
    path('register-oldage/', register_oldage_view, name='register_oldage'),
    path('register-donor/', register_donor_view, name='register_donor'),
    

    # Login routes
    path('login/', TemplateView.as_view(template_name='login_choice.html'), name='login'),
    path('login-donor/', login_donor_view, name='login_donor'),
    path('login-oldage/', login_oldage_view, name='login_oldage'),
    path('homes/', TemplateView.as_view(template_name='homes_list.html'), name='homes_list'),
    path('dashboard-donor/', donor_dashboard_view, name='dashboard_donor'),
    path('dashboard-oldage/', oldage_dashboard_view, name='dashboard_oldage'),
    path('logout/', logout_view, name='logout'),

]


