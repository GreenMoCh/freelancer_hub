from django.urls import path

from .views import (

    ProjectListView,
    CreateProjectView,
    ProjectDetailView,
    UpdateProjectView,
    DeleteProjectView,

    ApplyProjectView,
    ApplicationListView,
)

urlpatterns = [

    path(
        '',
        ProjectListView.as_view()
    ),

    path(
        'create/',
        CreateProjectView.as_view()
    ),

    path(
        '<int:pk>/',
        ProjectDetailView.as_view()
    ),

    path(
        '<int:pk>/update/',
        UpdateProjectView.as_view()
    ),

    path(
        '<int:pk>/delete/',
        DeleteProjectView.as_view()
    ),

    path(
        'apply/',
        ApplyProjectView.as_view()
    ),

    path(
        'applications/',
        ApplicationListView.as_view()
    ),
]