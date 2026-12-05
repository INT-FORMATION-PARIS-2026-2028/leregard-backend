from django.test import SimpleTestCase


class WelcomeTests(SimpleTestCase):
    def test_welcome_message(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Bienvenue sur l'API LeRegard"})
