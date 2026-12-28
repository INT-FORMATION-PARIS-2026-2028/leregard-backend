from django.contrib import admin
from django.urls import include, path

from core.views import welcome

urlpatterns = [
    path("", welcome, name="welcome"),
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
    path("api/articles/", include("articles.urls")),
    path("api/medias/", include("medias.urls")),
    path("api/publicites/", include("publicites.urls")),
    path("api/recherche/", include("recherche.urls")),
    path("api/commentaires/", include("commentaires.urls")),
    path("api/newsletter/", include("newsletter.urls")),
    path("api/abonnements/", include("abonnements.urls")),
    path("api/statistiques/", include("statistiques.urls")),
]
