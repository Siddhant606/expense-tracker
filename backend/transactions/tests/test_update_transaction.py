from decimal import Decimal

from django.urls import reverse
from rest_framework import status

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class TransactionUpdateAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()

        self.transaction = Transaction.objects.create(
            user=self.user,
            amount=Decimal("100.00"),
            transaction_date="2026-07-20",
            description="Breakfast",
            notes="Old note",
            category=Category.FOOD,
        )

    def test_user_can_update_own_transaction(self):
        url = reverse(
            "transaction-detail",
            kwargs={"pk": self.transaction.id},
        )

        payload = {
            "amount": "250.00",
            "transaction_date": "2026-07-21",
            "description": "Lunch",
            "notes": "Updated note",
            "category": Category.FOOD,
        }

        response = self.client.put(
            url,
            payload,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.transaction.refresh_from_db()

        self.assertEqual(
            self.transaction.amount,
            Decimal("250.00"),
        )

        self.assertEqual(
            self.transaction.description,
            "Lunch",
        )

        self.assertEqual(
            self.transaction.notes,
            "Updated note",
        )

    def test_user_cannot_update_another_users_transaction(self):
        other_user = self.user.__class__.objects.create_user(
            username="otheruser",
            email="other@example.com",
            password="StrongPassword123",
        )

        other_transaction = Transaction.objects.create(
            user=other_user,
            amount=Decimal("500.00"),
            transaction_date="2026-07-20",
            description="Secret",
            category=Category.OTHER,
        )

        url = reverse(
            "transaction-detail",
            kwargs={"pk": other_transaction.id},
        )

        payload = {
            "amount": "999.00",
            "transaction_date": "2026-07-21",
            "description": "Hack Attempt",
            "notes": "",
            "category": Category.OTHER,
        }

        response = self.client.put(
            url,
            payload,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND,
        )