from django.shortcuts import render

from budget.serializers import UserSerializer,ExpenseSerializer

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView

from rest_framework.response import Response

from rest_framework import authentication,permissions

from budget.models import Expense

class UserCreateView(CreateAPIView):

    serializer_class = UserSerializer


class ExpenseListCreateView(CreateAPIView):

    serializer_class = ExpenseSerializer

    authentication_classes = [authentication.BasicAuthentication]

    permission_classes = [permissions.IsAuthenticated]


    def perform_create(self, serializer):
        
        serializer.save(owner = self.request.user)




    def get(self,request,*args,**kwargs):

        qs = Expense.objects.filter(owner = request.user)

        serializer_instance = ExpenseSerializer(qs,many =True)

        return Response(data = serializer_instance.data)


class ExpenseRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):


    def put(self,request,*args,**kwargs):

        serializer_class = ExpenseSerializer

        queryset = Expense.objects.all()

        authentication_classes = [authentication.BasicAuthentication]

        self.permission_classes = [permissions.IsAuthenticated]

        