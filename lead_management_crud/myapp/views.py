from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from myapp.models import Lead
from myapp.serializers import LeadSerializer

# Create your views here.

class LeadListCreateView(APIView):

    def get(self,request,*args,**kwargs):

        qs = Lead.objects.all()

        # qs => pynt [serialization]

        serializer_instance = LeadSerializer(qs,many = True)

        return Response(data=serializer_instance.data)
    
    def post(self,request,*args,**kwargs):

        form_data = request.data

        # pynt => qs [deserialization]

        serializer_instance = LeadSerializer(data = form_data)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)


class LeadRetrieveUpdateDeleteView(APIView):

    def get(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        qs = Lead.objects.get(id = id)

        # qs => pynt [serialization]

        serializer_instance = LeadSerializer(qs,many = False)

        return Response(data=serializer_instance.data)
    
    
    
    def put(self,request,*args,**kwargs):

         id = kwargs.get("pk")

         form_data = request.data

         lead_object = Lead.objects.get(id=id)

         serializer_instance = LeadSerializer(data = form_data,instance=lead_object)

         if serializer_instance.is_valid():

             serializer_instance.save()

             return Response(data=serializer_instance.data)
        
         else:

             return Response(data=serializer_instance.errors)
        

    def delete(self,request,*args,**kwargs):

         id = kwargs.get("pk")

         Lead.objects.get(id=id).delete()

         return Response(data={"message":"deleted...."})
        
    

    

