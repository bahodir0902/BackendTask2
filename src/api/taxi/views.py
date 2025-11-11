import pandas as pd
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema
from rest_framework.views import APIView

from src.apps.taxi.pagination import ReportPagination
from src.api.taxi.serializers import AllRecordsSerializer, ReportSerializer
from src.apps.taxi.models import Report


@extend_schema(
    tags=["Report"],
    request=None,
    responses=ReportSerializer
)
class ReportViewSet(viewsets.GenericViewSet):
    serializer_class = ReportSerializer
    queryset = Report.objects.all()

    @action(methods=['get'], detail=False, url_path="/")
    def report(self, request):
        qs = self.get_queryset()
        serializer = self.get_serializer(qs)
        return Response(serializer.data)


@extend_schema(
    tags=['All Records'],
    request=None,
    responses=AllRecordsSerializer
)
class AllRecordsViewSet(viewsets.ReadOnlyModelViewSet):
    pagination_class = ReportPagination
    queryset = Report.objects.all()
    serializer_class = AllRecordsSerializer

# Agar APIView kerak bolsa
# class ReportAPIView(APIView):
#     def get(self, request):
#         qs = Report.objects.all()
#         serializer = ReportSerializer(qs)
#         return Response(serializer.data, status=status.HTTP_200_OK)
