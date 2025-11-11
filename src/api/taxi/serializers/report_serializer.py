from rest_framework import serializers
from src.apps.taxi.models import Report
from django.db.models import Avg, Max, Q, Sum


class ReportSerializer(serializers.ModelSerializer):
    short_trips = serializers.SerializerMethodField()
    medium_trips = serializers.SerializerMethodField()
    long_trips = serializers.SerializerMethodField()
    very_long_trips = serializers.SerializerMethodField()
    avg_distance = serializers.SerializerMethodField()
    max_distance = serializers.SerializerMethodField()
    total_distance = serializers.SerializerMethodField()

    class Meta:
        model = Report
        fields = [
            "short_trips", "medium_trips", "long_trips",
            "very_long_trips", "avg_distance", "max_distance",
            "total_distance"
        ]

    def get_short_trips(self, obj: Report) -> int:
        return Report.objects.filter(trip_distance__lt=1).count()

    def get_medium_trips(self, obj: Report) -> int:
        return Report.objects.filter(
            Q(trip_distance__gte=1) &
            Q(trip_distance__lt=5)
        ).count()

    def get_long_trips(self, obj: Report) -> int:
        return Report.objects.filter(
            Q(trip_distance__gte=5) &
            Q(trip_distance__lte=10)
        ).count()

    def get_very_long_trips(self, obj: Report) -> int:
        return Report.objects.filter(trip_distance__gte=10).count()

    def get_avg_distance(self, obj: Report) -> float | int:
        return Report.objects.aggregate(avg=Avg("trip_distance"))["avg"]

    def get_max_distance(self, obj: Report) -> float | int:
        return Report.objects.aggregate(max=Max("trip_distance"))["max"]

    def get_total_distance(self, obj: Report) -> float | int:
        return Report.objects.aggregate(total=Sum("trip_distance"))["total"]
