from rest_framework import generics
from rest_framework.permissions import (
    IsAuthenticated
)

from .models import (
    Project,
    Application
)

from .serializers import (
    ProjectSerializer,
    ApplicationSerializer
)


# LIST PROJECTS

class ProjectListView(
    generics.ListAPIView
):

    queryset = Project.objects.all().order_by(
        '-created_at'
    )

    serializer_class = ProjectSerializer


# CREATE PROJECT

class CreateProjectView(
    generics.CreateAPIView
):

    serializer_class = ProjectSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def perform_create(
        self,
        serializer
    ):

        serializer.save(
            client=self.request.user
        )


# PROJECT DETAILS

class ProjectDetailView(
    generics.RetrieveAPIView
):

    queryset = Project.objects.all()

    serializer_class = ProjectSerializer


# UPDATE PROJECT

class UpdateProjectView(
    generics.UpdateAPIView
):

    queryset = Project.objects.all()

    serializer_class = ProjectSerializer

    permission_classes = [
        IsAuthenticated
    ]


# DELETE PROJECT

class DeleteProjectView(
    generics.DestroyAPIView
):

    queryset = Project.objects.all()

    serializer_class = ProjectSerializer

    permission_classes = [
        IsAuthenticated
    ]


# APPLY TO PROJECT

class ApplyProjectView(
    generics.CreateAPIView
):

    serializer_class = ApplicationSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def perform_create(
        self,
        serializer
    ):

        serializer.save(
            freelancer=self.request.user
        )


# LIST APPLICATIONS

class ApplicationListView(
    generics.ListAPIView
):

    queryset = Application.objects.all()

    serializer_class = (
        ApplicationSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]