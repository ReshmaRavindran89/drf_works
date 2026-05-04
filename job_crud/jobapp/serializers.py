from rest_framework import serializers


class JobSerializer(serializers.Serializer):

    title = serializers.CharField()

    description = serializers.CharField()

    location = serializers.CharField()

    experience = serializers.CharField()

    salary = serializers.IntegerField()

