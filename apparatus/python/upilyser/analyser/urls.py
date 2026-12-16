from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("generate/", views.generate_csv, name="generate_csv"),
    path("download/", views.download_csv, name="download_csv"),
    path("download-flagged/", views.download_flagged_csv, name="download_flagged_csv"),
    path("analyse/", views.analyse, name="analyse"),
    path("clear/", views.clear, name="clear"),
]
