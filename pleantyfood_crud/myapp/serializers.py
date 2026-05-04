from rest_framework import serializers
from myapp.models import FoodShare

class FoodShareSerializer(serializers.ModelSerializer):

    class Meta:

        model = FoodShare

        fields = "__all__"

        read_only_fields = ["id","status","created_at"]

        

    # title = serializers.CharField()
    # description = serializers.CharField()
    # quantity = serializers.CharField()
    # food_type = serializers.CharField()
    # prepared_for = serializers.CharField()
    # location = serializers.CharField()
    # contact_phone = serializers.CharField()
    # available_until = serializers.DateTimeField()
    # status = serializers.CharField()
    # created_at = serializers.DateTimeField()
    


