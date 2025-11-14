from rest_framework import serializers
from django.contrib.auth import get_user_model
User = get_user_model()
from django.contrib.auth.password_validation import validate_password

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only = True,validators=[validate_password])
    password2 = serializers.CharField(write_only=True)

    def validate(self,data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({"password":"passwords do not match"})
        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError({"username":"Username already exists"})
        if User.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError({"email":"Email already exists"})
        return data
    
    def create(self,validated_data):
        user = User(
            username = validated_data['username'],
            email = validated_data['email']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user
    
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    
