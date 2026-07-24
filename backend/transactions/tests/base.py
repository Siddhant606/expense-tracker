from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


class AuthenticatedAPITestCase(APITestCase):
    """
    Base class for authenticated API tests.
    """

    def setUp(self):
        self.user = User.objects.create_user(
            username="johndoe",
            email="john@example.com",
            password="StrongPassword123",
            first_name="John",
            last_name="Doe",
        )
        self.other_user = User.objects.create_user(
    username="otheruser",
    email="other@example.com",
    password="password123",
)

        refresh = RefreshToken.for_user(self.user)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {refresh.access_token}"
        )