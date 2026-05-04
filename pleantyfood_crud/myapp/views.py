from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView

from myapp.models import FoodShare
from myapp.serializers import FoodShareSerializer


class FoodShareListCreateView(ListAPIView,CreateAPIView):

    serializer_class = FoodShareSerializer

    queryset = FoodShare.objects.all()


    # def get(self,request,*args,**kwargs):

    #     qs = FoodShare.objects.all()

    #     #qs => pynt [serialization]

    #     serializer_instance = FoodShareSerializer(qs,many=True)

    #     return Response(data=serializer_instance.data)
    

    # def post(self,request,*args,**kwargs):

    #     form_data = request.data

    #     # pynt => qs [deserialization]

    #     serializer_instance = FoodShareSerializer(data = form_data)

    #     if serializer_instance.is_valid():

    #         serializer_instance.save()

    #         # cleaned_data = serializer_instance.validated_data

    #         # FoodShare.objects.create(**cleaned_data)

    #         return Response(data=serializer_instance.data)
        
    #     else:

    #         return Response(data=serializer_instance.errors)
        
class FoodShareretrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    serializer_class = FoodShareSerializer

    queryset = FoodShare.objects.all()

    # def get(self,request,*args,**kwargs):

    #     id = kwargs.get("pk")

    #     qs = FoodShare.objects.get(id = id)

    #     # qs => pynt [serialization]

    #     serializer_instance = FoodShareSerializer(qs,many = False)

    #     return Response(data=serializer_instance.data)
    

    # def put(self,request,*args,**kwargs):

    #     id = kwargs.get("pk")

    #     form_data = request.data

    #     food_share_object = FoodShare.objects.get(id=id)

    #     serializer_instance = FoodShareSerializer(data = form_data,instance=food_share_object)

    #     if serializer_instance.is_valid():

    #         serializer_instance.save()

    #         # cleaned_data = serializer_instance.validated_data

    #         # FoodShare.objects.filter(id=id).update(**cleaned_data)

    #         return Response(data=serializer_instance.data)
        
    #     else:

    #         return Response(data=serializer_instance.errors)
        
        
        
    
    # def delete(self,request,*args,**kwargs):

    #     id = kwargs.get("pk")

    #     FoodShare.objects.get(id=id).delete()

    #     return Response(data={"message":"deleted...."})
    
    

