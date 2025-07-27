from django.contrib import admin
from django.urls import path, include
from events.views import home_view
from events import views 
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('', include('events.urls')),
    path('users/', include('users.urls')),

    path('participant/events/rsvp/<int:event_id>/', views.rsvp_event, name='rsvp_event'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
