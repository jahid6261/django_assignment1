
from django.shortcuts import render, redirect, get_object_or_404
from .models import Category ,Event,Participant
from .forms import CategoryForm
from django.db.models import Prefetch, Count
from django.utils import timezone
from datetime import datetime
from django.contrib.auth.decorators import login_required
from .models import Event

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'events/category_list.html', {'categories': categories})

def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'events/category_form.html', {'form': form})

def category_update(request, id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'events/category_form.html', {'form': form})

def category_delete(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()
    return redirect('category_list')






def event_list(request):
    query = request.GET.get('q')
    events = Event.objects.select_related('category')

    if query:
        events = events.filter(name__icontains=query) | events.filter(location__icontains=query)

    return render(request, 'events/event_list.html', {'events': events})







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