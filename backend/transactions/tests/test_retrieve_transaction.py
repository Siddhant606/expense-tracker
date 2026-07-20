from decimal import Decimal

from django.urls import reverse
from rest_framework import status

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class TransactionRetrieveAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()

        self.transaction = Transaction.objects.create(
            user=self.user,
            amount=Decimal("1500.00"),
            transaction_date="2026-07-20",
            description="Groceries",
            notes="Weekly shopping",
            category=Category.FOOD,
        )

    def test_user_can_retrieve_own_transaction(self):
        url = reverse(
            "transaction-detail",
            kwargs={"pk": self.transaction.id},
        )

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.assertEqual(
            response.data["data"]["id"],
            self.transaction.id,
        )

        self.assertEqual(
            response.data["data"]["description"],
            "Groceries",
        )

    def test_user_cannot_retrieve_another_users_transaction(self):
        other_user = self.user.__class__.objects.create_user(
            username="otheruser",
            email="other@example.com",
            password="StrongPassword123",
        )

        other_transaction = Transaction.objects.create(
            user=other_user,
            amount=Decimal("999.00"),
            transaction_date="2026-07-21",
            description="Secret",
            category=Category.OTHER,
        )

        url = reverse(
            "transaction-detail",
            kwargs={"pk": other_transaction.id},
        )

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND,
        )