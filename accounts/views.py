from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required
from projects.models import Project



def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard_view(request):
    projects = Project.objects.filter(user=request.user)

    return render(
        request,
        'accounts/dashboard.html',
        {'projects': projects}
    )
    
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render

from projects.models import Project
from deployments.models import Deployment


@login_required
def dashboard_view(request):
    user_projects = Project.objects.filter(user=request.user)

    search_query = request.GET.get('q', '').strip()

    if search_query:
        user_projects = user_projects.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    deployments = Deployment.objects.filter(
        project__user=request.user
    ).select_related('project')

    context = {
        'projects': user_projects.order_by('-created_at'),
        'total_projects': Project.objects.filter(
            user=request.user
        ).count(),
        'total_deployments': deployments.count(),
        'successful_deployments': deployments.filter(
            status='success'
        ).count(),
        'running_deployments': deployments.filter(
            status='running'
        ).count(),
        'recent_deployments': deployments.order_by(
            '-created_at'
        )[:5],
        'search_query': search_query,
    }

    return render(request, 'accounts/dashboard.html', context)