from django.shortcuts import render
from rest_framework import generics
from .serializers import RegisterSerializer, LoginSerializer, UserSerializer
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

class registerView (generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    authentication_classes = []
    serializer_class = RegisterSerializer

class loginView (generics.CreateAPIView):
    permission_classes = (AllowAny,)
    authentication_classes = []
    serializer_class = LoginSerializer
    def post (self, request, *args, **kwargs):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            user_serializer = UserSerializer(user)
            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token),
                "user": user_serializer.data
            })
        else:
            return Response({"error":"Invalid Credentials"}, status=401)
        

class dashboardView (APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = ("rest_framework_simplejwt.authentication.JWTAuthentication",)
    def get (self, request):
        user= request.user
        user_serializer = UserSerializer(user)
        return Response({"message":"Welcome to the Dashboard!", "user": user_serializer.data}, status=200)