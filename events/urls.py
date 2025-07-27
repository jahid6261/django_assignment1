from django.urls import path
from . import views
from .views import dashboard_view

urlpatterns = [
    path('categories/', views.category_list, name='category_list'),
    path('categories/create/', views.category_create, name='category_create'),
    path('categories/update/<int:id>/', views.category_update, name='category_update'),
    path('categories/delete/<int:id>/', views.category_delete, name='category_delete'),
    path('events/', views.event_list, name='event_list'),
    path('events/category/<int:category_id>/', views.event_filter_by_category, name='event_filter_by_category'),
    path('events/filter-by-date/', views.event_filter_by_date, name='event_filter_by_date'),
      path('dashboard/', dashboard_view, name='dashboard'),

      path('participants/', views.participant_list, name='participant_list'),


]
