from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.db.models import Prefetch, Count, Q
from django.utils import timezone
from datetime import datetime
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Category, Event, Participant
from .forms import CategoryForm

# Converted to CBV: Category List
class CategoryListView(ListView):
    model = Category
    template_name = 'events/category_list.html'
    context_object_name = 'categories'

# Converted to CBV: Category Create
class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'events/category_form.html'
    success_url = reverse_lazy('category_list')

# Converted to CBV: Category Update
class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'events/category_form.html'
    success_url = reverse_lazy('category_list')

# Converted to CBV: Category Delete
class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'events/category_confirm_delete.html'  # Create this template
    success_url = reverse_lazy('category_list')

# Converted to CBV: Event List with search
class EventListView(ListView):
    model = Event
    template_name = 'events/event_list.html'
    context_object_name = 'events'

    def get_queryset(self):
        query = self.request.GET.get('q')
        qs = Event.objects.select_related('category')
        if query:
            qs = qs.filter(Q(name__icontains=query) | Q(location__icontains=query))
        return qs

# Remaining Function-Based Views

def event_detail(request, id):
    event = Event.objects.prefetch_related('participants').get(id=id)
    return render(request, 'events/event_detail.html', {'event': event})

def dashboard_view(request):
    total_participants = Participant.objects.count()
    total_events = Event.objects.count()

    upcoming_events = Event.objects.filter(date__gte=timezone.now().date()).count()
    past_events = Event.objects.filter(date__lt=timezone.now().date()).count()

    events_today = Event.objects.filter(date=timezone.now().date())

    return render(request, 'events/dashboard.html', {
        'total_participants': total_participants,
        'total_events': total_events,
        'upcoming_events': upcoming_events,
        'past_events': past_events,
        'events_today': events_today
    })

def event_filter_by_category(request, category_id):
    events = Event.objects.filter(category_id=category_id)
    return render(request, 'events/event_list.html', {'events': events})

def event_filter_by_date(request):
    start = request.GET.get('start')
    end = request.GET.get('end')

    events = Event.objects.all()

    if start and end:
        try:
            start_date = datetime.strptime(start, '%Y-%m-%d').date()
            end_date = datetime.strptime(end, '%Y-%m-%d').date()
            events = events.filter(date__range=(start_date, end_date))
        except:
            pass

    return render(request, 'events/event_list.html', {'events': events})

def participant_list(request):
    participants = Participant.objects.all()
    return render(request, 'events/participant_list.html', {'participants': participants})

def home_view(request):
    events = Event.objects.annotate(num_participants=Count('participant'))
    return render(request, 'events/home.html', {'events': events})

@login_required
def rsvp_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    user = request.user

    if user not in event.rsvped_users.all():
        event.rsvped_users.add(user)
        event.save()

    return redirect('participant_dashboard')
