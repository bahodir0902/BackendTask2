from rest_framework import serializers
from src.apps.taxi.models import Report

class AllRecordsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = "__all__"

