from django.db import models
from django.db.models import Q, Avg, Max, Sum

class Report(models.Model):
    vendor_id = models.CharField(max_length=10)
    pickup_datetime = models.DateTimeField()
    dropoff_datetime = models.DateTimeField()
    passenger_count = models.IntegerField()
    trip_distance = models.DecimalField(max_digits=10, decimal_places=2)
    pickup_longitude = models.FloatField()
    pickup_latitude = models.FloatField()
    rate_code = models.IntegerField()
    store_and_fwd_flag = models.BooleanField()
    dropoff_longitude = models.FloatField()
    dropoff_latitude = models.FloatField()
    payment_type = models.CharField(max_length=10)
    fare_amount = models.DecimalField(max_digits=10, decimal_places=2)
    surcharge = models.DecimalField(max_digits=10, decimal_places=2)
    mta_tax = models.DecimalField(max_digits=10, decimal_places=2)
    tip_amount = models.DecimalField(max_digits=10, decimal_places=2)
    tolls_amount = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'Report'
        verbose_name = 'Report'
        verbose_name_plural = 'Reports'
        indexes = [
            models.Index(fields=["pickup_datetime", "dropoff_datetime"]),
        ]

    @property
    def get_short_trips(self) -> int:
        return Report.objects.filter(trip_distance__lt=1).count()

    @property
    def get_medium_trips(self) -> int:
        return Report.objects.filter(
            Q(trip_distance__gte=1) &
            Q(trip_distance__lt=5)
        ).count()

    @property
    def get_long_trips(self) -> int:
        return Report.objects.filter(
            Q(trip_distance__gte=5) &
            Q(trip_distance__lte=10)
        ).count()

    @property
    def get_very_long_trips(self) -> int:
        return Report.objects.filter(trip_distance__gte=10).count()

    @property
    def get_avg_distance(self) -> float | int:
        return Report.objects.aggregate(avg=Avg("trip_distance"))["avg"]

    @property
    def get_max_distance(self) -> float | int:
        return Report.objects.aggregate(max=Max("trip_distance"))["max"]

    @property
    def get_total_distance(self) -> float | int:
        return Report.objects.aggregate(total=Sum("trip_distance"))["total"]