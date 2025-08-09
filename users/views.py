from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group, User
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.utils.http import urlsafe_base64_decode
from django.contrib.auth.tokens import default_token_generator
from .forms import  ProfileUpdateForm, CustomPasswordChangeForm ,CustomUserCreationForm
from events.models import Event
from events.forms import EventForm, CategoryForm
from django.contrib.auth.views import PasswordChangeView, PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView, PasswordResetCompleteView
from django.urls import reverse_lazy
from django.contrib.auth import update_session_auth_hash









class SignupView(View):
    def get(self, request):
        form = CustomUserCreationForm()
        return render(request, 'users/signup.html', {'form': form})

    def post(self, request):
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False 
            user.save()

            participant_group = Group.objects.get(name='Participant')
            user.groups.add(participant_group)

           

            messages.success(request, "Signup successful. Please check your email to activate your account.")
            return render(request, 'users/signup_pending.html')
        return render(request, 'users/signup.html', {'form': form})


def activate_account(request, uidb64, token):
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        messages.success(request, "Your account has been activated. Please login now.")
        return redirect('login')
    else:
        return render(request, 'users/activation_invalid.html')




class LoginView(View):
    def get(self, request):
        return render(request, 'users/login.html')

    def post(self, request):
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_active:
            login(request, user)
            return redirect('dashboard_redirect')
        messages.error(request, "Invalid credentials or account not activated.")
        return render(request, 'users/login.html')


class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('login')


@login_required
def dashboard_redirect(request):
    if request.user.groups.filter(name='Admin').exists():
        return redirect('admin_dashboard')
    elif request.user.groups.filter(name='Organizer').exists():
        return redirect('organizer_dashboard')
    elif request.user.groups.filter(name='Participant').exists():
        return redirect('participant_dashboard')
    else:
        return HttpResponseForbidden("No group assigned.")




def group_required(group_name):
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            if request.user.is_authenticated and request.user.groups.filter(name=group_name).exists():
                return view_func(request, *args, **kwargs)
            return HttpResponseForbidden("You are not authorized to access this page.")
        return _wrapped_view
    return decorator





@login_required
@group_required('Admin')
def admin_dashboard(request):
    return render(request, 'users/admin_dashboard.html')


@login_required
@group_required('Organizer')
def organizer_dashboard(request):
    return render(request, 'users/organizer_dashboard.html')


@login_required
@group_required('Participant')
def participant_dashboard(request):
  
    rsvped_events = request.user.rsvped_events.all()
    return render(request, 'users/participant_dashboard.html', {'rsvped_events': rsvped_events})



@login_required
@group_required('Organizer')
def event_create(request):
    form = EventForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('event_list')
    return render(request, 'events/event_form.html', {'form': form})


@login_required
@group_required('Organizer')
def event_update(request, id):
    event = get_object_or_404(Event, id=id)
    form = EventForm(request.POST or None, instance=event)
    if form.is_valid():
        form.save()
        return redirect('event_list')
    return render(request, 'events/event_form.html', {'form': form})


@login_required
@group_required('Admin')
def event_delete(request, id):
    event = get_object_or_404(Event, id=id)
    event.delete()
    return redirect('event_list')


@login_required
@group_required('Organizer')
def category_create(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'events/category_form.html', {'form': form})


@login_required
@group_required('Organizer')
def category_update(request, id):
    category = get_object_or_404(category, id=id)
    form = CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'events/category_form.html', {'form': form})


@login_required
@group_required('Admin')
def category_delete(request, id):
    category = get_object_or_404(category, id=id)
    category.delete()
    return redirect('category_list')




@login_required
@group_required('Participant')
def participant_event_list(request):
    events = Event.objects.all()
    return render(request, 'events/participant_events.html', {'events': events})



@login_required
def rsvp_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.user in event.participants.all():
        messages.info(request, "You have already RSVP’d to this event.")
    else:
        event.participants.add(request.user)
        messages.success(request, "Successfully RSVP’d to the event.")
    return redirect('participant_event_list')


@login_required
def participant_dashboard(request):
    rsvped_events = request.user.rsvped_events.all()
    return render(request, 'users/participant_dashboard.html', {'rsvped_events': rsvped_events})




@login_required
def dashboard_redirect(request):
    if request.user.groups.filter(name='Admin').exists():
        return redirect('admin_dashboard')
    elif request.user.groups.filter(name='Organizer').exists():
        return redirect('organizer_dashboard')
    else:
        return redirect('participant_dashboard')
    


@login_required
def profile_view(request):
    return render(request, 'users/profile.html')

@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=request.user)
    return render(request, 'users/edit_profile.html', {'form': form})

@login_required
def change_password(request):
    if request.method == 'POST':
        form = CustomPasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Password changed successfully.")
            return redirect('profile')
    else:
        form = CustomPasswordChangeForm(user=request.user)
    return render(request, 'users/change_password.html', {'form': form})

# Password Reset Views (Django built-in)
class CustomPasswordResetView(PasswordResetView):
    template_name = 'users/password_reset.html'
    email_template_name = 'users/password_reset_email.html'
    subject_template_name = 'users/password_reset_subject.txt'
    success_url = reverse_lazy('password_reset_done')

class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    template_name = 'users/password_reset_confirm.html'
    success_url = reverse_lazy('password_reset_complete')