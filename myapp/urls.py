from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home/', views.home, name='home'),
    path('register/', views.freelancer_register, name='freelancer_register'),
    path('dashboard/', views.freelancers_dashboard, name='freelancers_dashboard'),
    path('profile/<int:pk>/', views.freelancer_profile, name='freelancer_profile'),
    
    path('admin-database/', views.freelancer_list_view, name='freelancer_list'),
    path('admin-database/view/', views.freelancer_list_view, name='freelancer_list_view'),
    
    path('edit/<int:pk>/', views.edit_freelancer, name='edit_freelancer'),
    path('delete/<int:pk>/', views.delete_freelancer, name='delete_freelancer'),
    
    path('owlytics-chat/', views.owlytics_chat_page, name='owlytics_chat_page'),
    path('send-chat-message/', views.send_chat_message, name='send_chat_message'),
    path('get-chat-messages/', views.get_chat_messages, name='get_chat_messages'),
    
    # NEW TUNNEL PATHS FOR SEPARATE ADMIN CHAT PAGE
    path('admin-chat-hub/', views.admin_chat_dashboard_view, name='admin_chat_dashboard_view'),
    path('get-admin-threads/', views.get_admin_chat_threads, name='get_admin_chat_threads'),
]