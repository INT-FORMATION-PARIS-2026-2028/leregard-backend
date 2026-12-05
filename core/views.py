from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def welcome(request):
    """Page d'accueil de l'API : confirme que le service est démarré."""
    return Response({"message": "Bienvenue sur l'API LeRegard"})
