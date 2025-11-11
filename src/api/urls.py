from django.urls import path, include

urlpatterns = [
    path("report/", include("src.api.taxi.urls"))
]