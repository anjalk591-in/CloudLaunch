from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Deployment
from .serializers import DeploymentSerializer

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import DeploymentForm
from .models import Deployment

class DeploymentViewSet(viewsets.ModelViewSet):
    serializer_class = DeploymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Deployment.objects.filter(
            project__user=self.request.user
        )
        


@login_required
def create_deployment_view(request):

    if request.method == 'POST':
        form = DeploymentForm(request.POST, user=request.user)

        if form.is_valid():
            deployment = form.save(commit=False)

            if deployment.project.user == request.user:
                deployment.status = 'pending'
                deployment.deployment_log = 'Deployment created and waiting to start.'
                deployment.save()

                return redirect('deployment_list')

    else:
        form = DeploymentForm(user=request.user)

    return render(
        request,
        'deployments/create_deployment.html',
        {'form': form}
    )



@login_required
def deployment_list_view(request):

    deployments = Deployment.objects.filter(
        project__user=request.user
    ).select_related('project').order_by('-created_at')

    return render(
        request,
        'deployments/deployment_list.html',
        {'deployments': deployments}
    )
@login_required
def deployment_detail_view(request, pk):

    deployment = get_object_or_404(
        Deployment,
        pk=pk,
        project__user=request.user
    )

    return render(
        request,
        'deployments/deployment_detail.html',
        {'deployment': deployment}
    )