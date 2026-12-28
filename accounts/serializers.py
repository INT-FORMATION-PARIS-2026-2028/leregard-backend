from rest_framework import serializers

from .models import User


class UserAdminSerializer(serializers.ModelSerializer):
    """Compte vu par un admin : seuls le rôle et l'état sont modifiables."""

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "role",
            "is_active",
            "date_joined",
            "last_login",
        ]
        read_only_fields = [
            "email",
            "first_name",
            "last_name",
            "date_joined",
            "last_login",
        ]

    def validate(self, attrs):
        # Évite qu'un admin perde son propre accès par erreur.
        if self.instance == self.context["request"].user:
            if attrs.get("role", User.Role.ADMIN) != User.Role.ADMIN:
                raise serializers.ValidationError(
                    {"role": "Vous ne pouvez pas retirer votre propre rôle d'admin."}
                )
            if not attrs.get("is_active", True):
                raise serializers.ValidationError(
                    {"is_active": "Vous ne pouvez pas désactiver votre propre compte."}
                )
        return attrs
