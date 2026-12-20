from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Project
from .serializers import ProjectSerializer
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import ProjectForm

    
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect
from .models import Project
from .forms import ProjectForm



class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        

@login_required
def create_project_view(request):

    if request.method == 'POST':
        form = ProjectForm(request.POST)

        if form.is_valid():
            project = form.save(commit=False)
            project.user = request.user
            project.save()

            return redirect('dashboard')

    else:
        form = ProjectForm()

    return render(
        request,
        'projects/create_project.html',
        {'form': form}
    )
    
    

@login_required
def project_list_view(request):
    projects = Project.objects.filter(user=request.user).order_by('-created_at')

    return render(
        request,
        'projects/project_list.html',
        {'projects': projects}
    )


@login_required
def project_detail_view(request, pk):
    project = get_object_or_404(
        Project,
        pk=pk,
        user=request.user
    )

    return render(
        request,
        'projects/project_detail.html',
        {'project': project}
    )


@login_required
def project_edit_view(request, pk):
    project = get_object_or_404(
        Project,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)

        if form.is_valid():
            form.save()
            return redirect('project_detail', pk=project.pk)
    else:
        form = ProjectForm(instance=project)

    return render(
        request,
        'projects/project_edit.html',
        {'form': form, 'project': project}
    )


@login_required
def project_delete_view(request, pk):
    project = get_object_or_404(
        Project,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        project.delete()
        return redirect('project_list')

    return render(
        request,
        'projects/project_delete.html',
        {'project': project}
    )