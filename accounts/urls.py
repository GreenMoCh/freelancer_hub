from django.urls import path

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import (
    RegisterView,
    MeView,
    DashboardView,
)

from accounts.views import FreelancerProfileView, ClientProfileView

urlpatterns = [

    # REGISTER
    path(
        'register/',
        RegisterView.as_view()
    ),

    # LOGIN
    path(
        'login/',
        TokenObtainPairView.as_view()
    ),

    # REFRESH TOKEN
    path(
        'refresh/',
        TokenRefreshView.as_view()
    ),

    # CURRENT USER
    path(
        'me/',
        MeView.as_view()
    ),

    # DASHBOARD
    path(
        'dashboard/',
        DashboardView.as_view()
    ),

    path(
        'freelancer/profile/',
        FreelancerProfileView.as_view()
),

    path(
        'client/profile/',
        ClientProfileView.as_view()
    ),
]