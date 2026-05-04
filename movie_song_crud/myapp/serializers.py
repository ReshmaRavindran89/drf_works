from rest_framework import serializers

from myapp.models import Movie,Song

class movieSerializer(serializers.ModelSerializer):

    song_count = serializers.SerializerMethodField(read_only = True)

    songs = serializers.SerializerMethodField(read_only = True)


    class Meta:

        model = Movie

        fields = "__all__"

        read_only_fields = ["id"]

    def get_song_count(self,obj):

        count = Song.objects.filter(movie=obj).count()

        return count
    
    def get_songs(self,obj):

        menu_items = Song.objects.filter(movie=obj)

        serializer_instance = SongSerializer(menu_items,many = True)

        return serializer_instance.data



class SongSerializer(serializers.ModelSerializer):

    class Meta:

        model = Song

        fields = "__all__"

        read_only_fields = ["id","movie"]

