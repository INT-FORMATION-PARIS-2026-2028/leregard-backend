from django.contrib import admin
from django.urls import path

from core.views import welcome

urlpatterns = [
    path("", welcome, name="welcome"),
    path("admin/", admin.site.urls),
]
