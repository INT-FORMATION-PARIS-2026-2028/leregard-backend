from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response


@api_view(["GET"])
@permission_classes([AllowAny])
def welcome(request):
    """Page d'accueil de l'API : confirme que le service est démarré."""
    return Response({"message": "Bienvenue sur l'API LeRegard"})
