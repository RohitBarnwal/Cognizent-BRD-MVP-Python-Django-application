from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required, user_passes_test # Import user_passes_test
from django.urls import reverse # Import reverse
from forms.models import FormSubmission
from post_joining.models import PostJoiningDetails

def hrss_rc_check(user):
    return user.is_authenticated and user.role in ['hrss', 'rc', 'admin']

hrss_rc_required = user_passes_test(hrss_rc_check, login_url='/login/')


def home(request):
    return render(request, 'home.html')

def register(request):
    return render(request, 'registration.html')

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        # Since we use email as the username, we can authenticate with it
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'dashboard')
            return redirect(next_url)
        else:
            # Add an error message for the user
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

@login_required # Protect this view
def dashboard(request):
    forms = FormSubmission.objects.filter(candidate=request.user)
    try:
        post_joining_details = PostJoiningDetails.objects.get(candidate=request.user)
    except PostJoiningDetails.DoesNotExist:
        post_joining_details = None
    context = {
        'forms_data': forms,
        'post_joining_details': post_joining_details,
    }
    return render(request, 'dashboard.html', context)

@login_required # Protect this view
def form_management(request):
    return render(request, 'form_management.html')

@login_required # Protect this view
def post_joining_details_view(request):
    return render(request, 'post_joining_details.html')

@hrss_rc_required # Protect this view with custom role check
def hrss_rc_report_view(request):
    return render(request, 'hrss_rc_report.html')