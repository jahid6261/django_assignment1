from django.urls import path
from . import views
from .views import dashboard_view,CategoryListView,CategoryCreateView,    CategoryUpdateView,CategoryDeleteView,EventListView

    




urlpatterns = [
        path('categories/', CategoryListView.as_view(), name='category_list'),
    path('categories/create/', CategoryCreateView.as_view(), name='category_create'),
    path('categories/update/<int:id>/', CategoryUpdateView.as_view(), name='category_update'),
    path('categories/delete/<int:id>/', CategoryDeleteView.as_view(), name='category_delete'),

    
    path('events/', EventListView.as_view(), name='event_list'),

    path('events/category/<int:category_id>/', views.event_filter_by_category, name='event_filter_by_category'),
    path('events/filter-by-date/', views.event_filter_by_date, name='event_filter_by_date'),
      path('dashboard/', dashboard_view, name='dashboard'),

      path('participants/', views.participant_list, name='participant_list'),


]
