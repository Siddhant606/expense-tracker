from decimal import Decimal

from django.urls import reverse

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class TransactionListAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()

        self.url = reverse("transactions")

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.EXPENSE,
            amount=Decimal("100.00"),
            transaction_date="2026-07-20",
            description="Breakfast",
            category=Category.FOOD,
        )

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.EXPENSE,
            amount=Decimal("250.00"),
            transaction_date="2026-07-21",
            description="Taxi",
            category=Category.TRANSPORT,
        )

    def test_authenticated_user_can_list_transactions(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
    len(response.data["data"]["results"]),
    2,
)

    def test_user_can_only_see_their_own_transactions(self):
        other_user = self.user.__class__.objects.create_user(
            username="anotheruser",
            email="another@example.com",
            password="StrongPassword123",
        )

        Transaction.objects.create(
            user=other_user,
            transaction_type=TransactionType.EXPENSE,
            amount=500,
            transaction_date="2026-07-22",
            description="Hidden Transaction",
            category=Category.OTHER,
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
    len(response.data["data"]["results"]),
    2,
)