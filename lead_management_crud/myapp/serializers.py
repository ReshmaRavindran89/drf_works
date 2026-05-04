

from rest_framework import serializers
from myapp.models import Lead



class LeadSerializer(serializers.ModelSerializer):

    class Meta:

        model = Lead

        fields = "__all__"

        read_only_fields = ["id","status","created_at","updated_at"]

        