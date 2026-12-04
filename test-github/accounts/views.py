from rest_framework import generics, permissions
from .serializers import RegisterSerializer, MeSerializer,User, UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

class RegisterView(generics.CreateAPIView): # post
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class MeView(generics.RetrieveAPIView): # get
    serializer_class = MeSerializer

    def get_object(self):
        return self.request.user

    
class UserListView(APIView):  # GET all users

    def get(self, request):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class UserDetailView(APIView):  # GET user by id

    def get(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)