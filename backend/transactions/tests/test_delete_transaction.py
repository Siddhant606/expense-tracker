from decimal import Decimal

from django.urls import reverse
from rest_framework import status

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class TransactionDeleteAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()

        self.transaction = Transaction.objects.create(
            user=self.user,
            amount=Decimal("350.00"),
            transaction_date="2026-07-20",
            description="Movie Ticket",
            category=Category.ENTERTAINMENT,
        )

    def test_user_can_delete_own_transaction(self):
        url = reverse(
            "transaction-detail",
            kwargs={"pk": self.transaction.id},
        )

        response = self.client.delete(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.assertEqual(
            Transaction.objects.count(),
            0,
        )

    def test_user_cannot_delete_another_users_transaction(self):
        other_user = self.user.__class__.objects.create_user(
            username="anotheruser",
            email="another@example.com",
            password="StrongPassword123",
        )

        other_transaction = Transaction.objects.create(
            user=other_user,
            amount=Decimal("999.00"),
            transaction_date="2026-07-20",
            description="Secret Transaction",
            category=Category.OTHER,
        )

        url = reverse(
            "transaction-detail",
            kwargs={"pk": other_transaction.id},
        )

        response = self.client.delete(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND,
        )

        self.assertEqual(
            Transaction.objects.count(),
            2,
        )