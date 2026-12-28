from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase

from .permissions import IsAdmin, IsJournaliste, IsRedacteur

User = get_user_model()


class LoginTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("lecteur@example.com", "MotDePasse!2027")

    def login(self, password):
        return self.client.post(
            reverse("login"), {"email": "lecteur@example.com", "password": password}
        )

    def test_nouveau_compte_est_lecteur(self):
        self.assertEqual(self.user.role, User.Role.LECTEUR)

    def test_login_renvoie_les_tokens(self):
        response = self.login("MotDePasse!2027")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(set(response.json()), {"access", "refresh"})

    def test_login_refuse_un_mauvais_mot_de_passe(self):
        self.assertEqual(self.login("mauvais").status_code, 401)

    def test_refresh_renvoie_un_nouveau_token(self):
        refresh = self.login("MotDePasse!2027").json()["refresh"]
        response = self.client.post(reverse("refresh"), {"refresh": refresh})
        self.assertEqual(response.status_code, 200)
        self.assertIn("access", response.json())

    def test_superuser_est_admin(self):
        admin = User.objects.create_superuser("admin@example.com", "MotDePasse!2027")
        self.assertEqual(admin.role, User.Role.ADMIN)
        self.assertTrue(admin.is_staff)


class PermissionTests(TestCase):
    def test_chaque_role_a_les_bons_droits(self):
        attendu = {
            User.Role.LECTEUR: (False, False, False),
            User.Role.JOURNALISTE: (True, False, False),
            User.Role.REDACTEUR: (True, True, False),
            User.Role.ADMIN: (True, True, True),
        }
        for role, droits in attendu.items():
            request = type("Request", (), {"user": User(role=role)})()
            obtenu = tuple(
                permission().has_permission(request, None)
                for permission in (IsJournaliste, IsRedacteur, IsAdmin)
            )
            self.assertEqual(obtenu, droits, role)


class UserManagementTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser("admin@example.com", "MotDePasse!2027")
        self.lecteur = User.objects.create_user("lecteur@example.com", "MotDePasse!2027")
        self.url = reverse("user-detail", args=[self.lecteur.pk])

    def test_acces_reserve_aux_admins(self):
        self.assertEqual(self.client.get(reverse("user-list")).status_code, 401)
        self.client.force_authenticate(self.lecteur)
        self.assertEqual(self.client.get(reverse("user-list")).status_code, 403)
        response = self.client.patch(self.url, {"role": "admin"})
        self.assertEqual(response.status_code, 403)

    def test_admin_filtre_et_recherche(self):
        self.client.force_authenticate(self.admin)
        for params in ({"role": "lecteur"}, {"search": "lecteur@"}):
            response = self.client.get(reverse("user-list"), params)
            emails = [user["email"] for user in response.json()["results"]]
            self.assertEqual(emails, ["lecteur@example.com"])

    def test_admin_change_role_mais_pas_email(self):
        self.client.force_authenticate(self.admin)
        response = self.client.patch(
            self.url, {"role": "journaliste", "email": "autre@example.com"}
        )
        self.assertEqual(response.status_code, 200)
        self.lecteur.refresh_from_db()
        self.assertEqual(self.lecteur.role, User.Role.JOURNALISTE)
        self.assertEqual(self.lecteur.email, "lecteur@example.com")

    def test_compte_desactive_ne_peut_plus_se_connecter(self):
        self.client.force_authenticate(self.admin)
        self.client.patch(self.url, {"is_active": False}, format="json")
        self.client.force_authenticate(None)
        response = self.client.post(
            reverse("login"),
            {"email": "lecteur@example.com", "password": "MotDePasse!2027"},
        )
        self.assertEqual(response.status_code, 401)

    def test_admin_ne_peut_pas_se_bloquer(self):
        self.client.force_authenticate(self.admin)
        url = reverse("user-detail", args=[self.admin.pk])
        for data in ({"role": "lecteur"}, {"is_active": False}):
            response = self.client.patch(url, data, format="json")
            self.assertEqual(response.status_code, 400)
