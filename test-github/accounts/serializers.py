from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","email","is_staff"]
        read_only_fields = fields
        
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True,
        validators = [validate_password]
    )

    class Meta:
        model = User
        fields = ["id","username","email","password"]
        read_only_fields = ["id"]

    def validate_email(self,value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def create(self,validated_data):
        return User.objects.create_user(**validated_data)

class MeSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","email","is_staff"]
        read_only_fields = fields
