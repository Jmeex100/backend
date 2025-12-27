# users/serializers.py
from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ['email', 'username', 'password', 'user_type', 'gender', 'date_of_birth', 'phone_number', 'department', 'enrollment_year']

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            username=validated_data['username'],
            password=validated_data['password']
        )
        for field in ['user_type', 'gender', 'date_of_birth', 'phone_number', 'department', 'enrollment_year']:
            if field in validated_data:
                setattr(user, field, validated_data[field])
        user.save()
        return user

class UserSerializer(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'user_type', 'gender', 'date_of_birth', 'phone_number', 'image', 'bio', 'department', 'enrollment_year', 'age', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at', 'age']