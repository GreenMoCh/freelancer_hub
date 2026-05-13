from rest_framework import serializers

from .models import (
    Project,
    Application
)


class ProjectSerializer(
    serializers.ModelSerializer
):

    client_name = serializers.CharField(
        source='client.username',
        read_only=True
    )

    class Meta:

        model = Project

        fields = '__all__'

        read_only_fields = (
            'client',
        )


class ApplicationSerializer(
    serializers.ModelSerializer
):

    freelancer_name = serializers.CharField(
        source='freelancer.username',
        read_only=True
    )

    class Meta:

        model = Application

        fields = '__all__'

        read_only_fields = (
            'freelancer',
        )