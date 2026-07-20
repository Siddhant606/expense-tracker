from decimal import Decimal
from django.urls import reverse
from rest_framework import status
from transactions.tests.base import AuthenticatedAPITestCase
from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)



class TransactionCreateAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()
        self.url = reverse("transactions")

    def test_authenticated_user_can_create_transaction(self):
        payload = {
            "amount": "1500.00",
            "transaction_date": "2026-07-20",
            "description": "Weekly grocery shopping",
            "notes": "Bought fruits and vegetables",
            "category": Category.FOOD,
        }

        response = self.client.post(
            self.url,
            payload,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
        )

        self.assertEqual(
            Transaction.objects.count(),
            1,
        )

        transaction = Transaction.objects.first()

        self.assertEqual(
            transaction.user,
            self.user,
        )

        self.assertEqual(
            transaction.amount,
            Decimal("1500.00"),
        )

        self.assertEqual(
            transaction.description,
            "Weekly grocery shopping",
        )

        self.assertEqual(
            transaction.category,
            Category.FOOD,
        )

        self.assertEqual(
            transaction.notes,
            "Bought fruits and vegetables",
        )

    def test_unauthenticated_user_cannot_create_transaction(self):
        self.client.credentials()

        payload = {
        "amount": "1500.00",
        "transaction_date": "2026-07-20",
        "description": "Weekly grocery shopping",
        "category": Category.FOOD,
        }

        response = self.client.post(
        self.url,
        payload,
        format="json",
    )

        self.assertEqual(
        response.status_code,
        status.HTTP_401_UNAUTHORIZED,
    )

        self.assertEqual(
        Transaction.objects.count(),
        0,
    )

    def test_amount_must_be_greater_than_zero(self):
        payload = {
        "amount": "0.00",
        "transaction_date": "2026-07-20",
        "description": "Invalid transaction",
        "category": Category.FOOD,
    }

        response = self.client.post(
        self.url,
        payload,
        format="json",
    )

        self.assertEqual(
        response.status_code,
        status.HTTP_400_BAD_REQUEST,
    )

        self.assertEqual(
        Transaction.objects.count(),
        0,
    )    