from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import (
    FreelancerProfile,
    ClientProfile
)

from .serializers import (
    FreelancerProfileSerializer,
    ClientProfileSerializer
)

from django.contrib.auth import get_user_model

from .serializers import RegisterSerializer, UserSerializer

User = get_user_model()


# REGISTER API

class RegisterView(generics.CreateAPIView):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer


# CURRENT USER API

class MeView(generics.RetrieveAPIView):

    permission_classes = [IsAuthenticated]

    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user


# ROLE-BASED RESPONSE

class DashboardView(generics.GenericAPIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        if user.role == 'ADMIN':

            return Response({
                'message': 'Welcome Admin',
                'role': 'ADMIN'
            })

        elif user.role == 'CLIENT':

            return Response({
                'message': 'Welcome Client',
                'role': 'CLIENT'
            })

        elif user.role == 'FREELANCER':

            return Response({
                'message': 'Welcome Freelancer',
                'role': 'FREELANCER'
            })

        return Response({
            'message': 'Unknown role'
        })

class FreelancerProfileView(
    generics.RetrieveUpdateAPIView
):

    serializer_class = (
        FreelancerProfileSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]

    def get_object(self):

        return FreelancerProfile.objects.get(
            user=self.request.user
        )


class ClientProfileView(
    generics.RetrieveUpdateAPIView
):

    serializer_class = (
        ClientProfileSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]

    def get_object(self):

        return ClientProfile.objects.get(
            user=self.request.user
        )