from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from myapp.models import Movie,Song
from myapp.serializers import movieSerializer,SongSerializer

class MovieListCreateView(APIView):

    def get(self,request,*args,**kwargs):

        qs = Movie.objects.all()

        #qs => pynt [serialization]

        serializer_instance = movieSerializer(qs,many=True)

        return Response(data=serializer_instance.data)
    

    def post(self,request,*args,**kwargs):

        form_data = request.data

        serializer_instance = movieSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        

class MovieRetrieveUpdateDeleteView(APIView):


    def get(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        qs = Movie.objects.get(id=id)

        serializer_instance = movieSerializer(qs)

        return Response(data=serializer_instance.data)
    

    def put(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        form_data = request.data

        movie_object = Movie.objects.get(id=id)

        serializer_instance = movieSerializer(data = form_data,instance=movie_object)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        

    def delete(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        Movie.objects.get(id=id).delete()

        return Response(data={"message":"deleted....."})
    

class SongCreateView(APIView):

    def post(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        form_data = request.data

        song_object = Song.objects.get(id=id)

        serializer_instance = SongSerializer(data= form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(song= song_object)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        

class SongRetrieveUpdateDeleteView(APIView):

    def get(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        qs = Song.objects.get(id=id)

        serializer_instance = SongSerializer(qs)

        return Response(data=serializer_instance.data)
    

    
    def put(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        form_data = request.data

        song_object = Song.objects.get(id=id)

        serializer_instance = SongSerializer(data = form_data,instance=song_object)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
    

    def delete(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        Song.objects.get(id=id).delete()

        return Response(data={"message":"deleted...."})
    




        
