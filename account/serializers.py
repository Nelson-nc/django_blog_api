from rest_framework import serializers
from .models import User


class UserViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'username']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'