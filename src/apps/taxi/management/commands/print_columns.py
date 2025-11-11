from django.core.management.base import BaseCommand
import pandas as pd
pd.set_option('display.max_columns', None)


class Command(BaseCommand):
    help = "Print excel columns"


    def handle(self, *args, **options):
        print("Loading data...")
        df = pd.read_excel('new_york_yaxi_1_mln.xlsx', parse_dates=[
            'pickup_datetime', 'dropoff_datetime'
        ])
        print(df.columns)
