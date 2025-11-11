from django.urls import path, include
from .views import AllRecordsViewSet, ReportViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('all', AllRecordsViewSet, basename='all-records')
router.register('', ReportViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
