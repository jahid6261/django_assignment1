from django.urls import path
from .views import SignupView, LoginView, LogoutView, dashboard_redirect, activate_account
from . import views 
from django.contrib.auth import views as auth_views
from .views import profile_view

urlpatterns = [
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('dashboard/', dashboard_redirect, name='dashboard_redirect'),

    path('activate/<uidb64>/<token>/', activate_account, name='activate_account'),

    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('organizer/dashboard/', views.organizer_dashboard, name='organizer_dashboard'),
    path('participant/dashboard/', views.participant_dashboard, name='participant_dashboard'),
    path('participant/events/', views.participant_event_list, name='participant_event_list'),

     path('rsvp/<int:event_id>/', views.rsvp_event, name='rsvp_event'),

         path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),




        path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('profile/change-password/', views.change_password, name='change_password'),

    
    path('password-reset/', views.CustomPasswordResetView.as_view(), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='users/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', views.CustomPasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='users/password_reset_complete.html'), name='password_reset_complete'),
]

    



