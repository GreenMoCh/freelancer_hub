from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import FreelancerProfile, ClientProfile

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = User

        fields = [
            'id',
            'username',
            'email',
            'password',
            'role'
        ]

    def create(self, validated_data):

        password = validated_data.pop('password')

        user = User(**validated_data)

        user.set_password(password)

        user.save()

        # CREATE PROFILE AUTOMATICALLY

        if user.role == 'FREELANCER':

            FreelancerProfile.objects.create(
                user=user,
                title='',
                skills=''
            )

        elif user.role == 'CLIENT':

            ClientProfile.objects.create(
                user=user
            )

        return user


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = '__all__'

from .models import (
    FreelancerProfile,
    ClientProfile
)


class FreelancerProfileSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = FreelancerProfile

        fields = '__all__'


class ClientProfileSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = ClientProfile

        fields = '__all__'