from django.shortcuts import render,get_object_or_404,redirect
from django.core.paginator import Paginator
from django.contrib import messages
from django.db.models import Q
# Create your views here.
from .models import Application
from .forms import ApplicationForm,SignupForm,LoginForm
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.shortcuts import render

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    return redirect('login')
    

@login_required
def dashboard(request):
    applications = Application.objects.filter(user=request.user)

    total = applications.count()
    applied = applications.filter(status='APPLIED').count()
    interview = applications.filter(status='INTERVIEW').count()
    selected = applications.filter(status='SELECTED').count()
    rejected = applications.filter(status='REJECTED').count()

    recent_applications = applications.order_by(
        '-applied_date', '-id'
    )[:5]

    return render(
        request,
        'accounts/dashboard.html',
        {
            'total': total,
            'applied': applied,
            'interview': interview,
            'selected': selected,
            'rejected': rejected,
            'recent_applications': recent_applications,
        }
    )

@login_required
def application_list(request):
    status = request.GET.get('status')
    search = request.GET.get('search')
    sort = request.GET.get('sort')

    valid_statuses = [
        choice[0] for choice in Application.STATUS_CHOICES
    ]

    if status not in valid_statuses:
        status = None

    applications = Application.objects.filter(user=request.user)

    if status:
        applications = applications.filter(status=status)

    if search:
        applications = applications.filter(
            Q(company__icontains=search) | Q(role__icontains=search)
        )

    if sort == 'oldest':
        applications = applications.order_by('applied_date')
    else:
        applications = applications.order_by('-applied_date')

    paginator = Paginator(applications, 2)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'accounts/application_list.html',
        {'applications': page_obj}
    )
    
@login_required
def application_detail(request, id):
    application = get_object_or_404(
        Application,
        id=id,
        user=request.user
    )

    return render(
        request,
        'accounts/application_detail.html',
        {'application': application}
    )
    
@login_required
def add_application(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST,user=request.user)
        form.instance.user = request.user
        
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            messages.success(request, "Application added successfully!")
            return redirect("application_list")
    else:
        form = ApplicationForm(user=request.user)

    return render(
        request,
        'accounts/add_application.html',
        {'form': form}
    )

@login_required
def edit_application(request, id):
    application = get_object_or_404(
        Application,
        id=id,
        user=request.user
    )

    if request.method == "POST":
        form = ApplicationForm(
            request.POST,
            instance=application,
            user=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Application updated successfully!")
            return redirect("application_list")

    else:
        form = ApplicationForm(
            instance=application,
            user=request.user
        )

    return render(
        request,
        'accounts/edit_application.html',
        {'form': form}
    )

@login_required
@require_POST
def delete_application(request, id):
    application = get_object_or_404(
        Application,
        id=id,
        user=request.user
    )

    application.delete()

    messages.success(request, "Application deleted successfully!")

    return redirect("application_list")

def signup(request):
    if request.method == "POST":
        form = SignupForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = SignupForm()

    return render(
        request,
        'accounts/signup.html',
        {'form': form}
    )

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard")
    else:
        form = LoginForm()

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )

def logout_view(request):
    logout(request)
    return redirect("login")
