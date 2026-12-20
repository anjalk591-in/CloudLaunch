from rest_framework import serializers
from .models import Deployment


class DeploymentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Deployment
        fields = [
            'id',
            'project',
            'version',
            'status',
            'deployment_log',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'status',
            'deployment_log',
            'created_at',
        ]