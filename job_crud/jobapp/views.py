from django.shortcuts import render

from rest_framework.response import Response
from rest_framework.views import APIView

from jobapp.models import Job
from jobapp.serializers import JobSerializer

# Create your views here.

class JobListCreateView(APIView):

    def get(self,request,*args,**kwargs):

        qs = Job.objects.all()

        # qs(query set) => python native type [serialization]

        serializer_instance = JobSerializer(qs,many=True)

        return Response(data=serializer_instance.data)
    

    def post(self,request,*args,**kwargs):

        form_data = request.data

        # python native type => query set [deserialization]

        serializer_instance = JobSerializer(data = form_data)

        if serializer_instance.is_valid():
        
            cleaned_data = serializer_instance.validated_data

            Job.objects.create(**cleaned_data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        



