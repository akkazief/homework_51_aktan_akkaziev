from django.urls import path

from core.views import create, details
urlpatterns = [
    path("", create, name="create"),
    path("details/", details, name="details"),

]