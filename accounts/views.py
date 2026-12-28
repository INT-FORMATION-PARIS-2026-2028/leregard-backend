from rest_framework import filters, generics

from .models import User
from .permissions import IsAdmin
from .serializers import UserAdminSerializer


class UserListView(generics.ListAPIView):
    """Liste des comptes. Recherche : ?search=... ; filtre : ?role=journaliste"""

    permission_classes = [IsAdmin]
    serializer_class = UserAdminSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["email", "first_name", "last_name"]

    def get_queryset(self):
        users = User.objects.order_by("email")
        role = self.request.query_params.get("role")
        return users.filter(role=role) if role else users


class UserDetailView(generics.RetrieveUpdateAPIView):
    """Détail d'un compte, changement de rôle, activation ou désactivation."""

    permission_classes = [IsAdmin]
    serializer_class = UserAdminSerializer
    queryset = User.objects.all()
    http_method_names = ["get", "patch", "head", "options"]
