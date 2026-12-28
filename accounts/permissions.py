from rest_framework.permissions import BasePermission

from .models import User


class HasRole(BasePermission):
    """Autorise les utilisateurs connectés dont le rôle est dans `roles`."""

    roles = ()

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.role in self.roles)


class IsJournaliste(HasRole):
    """Toute la rédaction : journalistes, rédacteurs et admins."""

    roles = (User.Role.JOURNALISTE, User.Role.REDACTEUR, User.Role.ADMIN)


class IsRedacteur(HasRole):
    """Rédacteurs et admins."""

    roles = (User.Role.REDACTEUR, User.Role.ADMIN)


class IsAdmin(HasRole):
    """Admins seulement."""

    roles = (User.Role.ADMIN,)
