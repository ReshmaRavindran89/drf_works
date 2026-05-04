from django.shortcuts import render

from myapp.serializers import UserSerializer

from myapp.serializers import UserSerializer

from rest_framework.generics import CreateAPIView



class UserCreateView(CreateAPIView):

    serializer_class = UserSerializer

    

