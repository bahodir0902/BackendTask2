from django.core.management.base import BaseCommand
import pandas as pd
from src.apps.taxi.models import Report

class Command(BaseCommand):
    help = "Import Excel dataset into the Report model"


    def handle(self, *args, **options):
        print("Reading")
        df = pd.read_excel('new_york_yaxi_1_mln.xlsx', parse_dates=[
            'pickup_datetime', 'dropoff_datetime'
        ])
        df.dropna(inplace=True)

        if 'store_and_fwd_flag' in df.columns:
            df['store_and_fwd_flag'] = df['store_and_fwd_flag'].map({'Y': True, 'N': False})

        records = []

        print("Importing")

        for index, row in df.iterrows():
            report = Report(
                vendor_id=row['vendor_id'],
                pickup_datetime=row['pickup_datetime'],
                dropoff_datetime=row['dropoff_datetime'],
                passenger_count=int(row['passenger_count']),
                trip_distance=row['trip_distance'],
                pickup_longitude=row['pickup_longitude'],
                pickup_latitude=row['pickup_latitude'],
                rate_code=int(row['rate_code']),
                store_and_fwd_flag=row['store_and_fwd_flag'],
                dropoff_longitude=row['dropoff_longitude'],
                dropoff_latitude=row['dropoff_latitude'],
                payment_type=row['payment_type'],
                fare_amount=row['fare_amount'],
                surcharge=row['surcharge'],
                mta_tax=row['mta_tax'],
                tip_amount=row['tip_amount'],
                tolls_amount=row['tolls_amount'],
                total_amount=row['total_amount'],
            )
            records.append(report)

        BATCH_SIZE = 10000
        for i in range(0, len(records), BATCH_SIZE):
            Report.objects.bulk_create(records[i:i+BATCH_SIZE], ignore_conflicts=True)

        print("Completed")
