from decimal import Decimal

from django.urls import reverse

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class TransactionTypeFilterAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()

        self.url = reverse("transactions")

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.EXPENSE,
            amount=Decimal("150.00"),
            transaction_date="2026-07-20",
            description="Lunch",
            category=Category.FOOD,
        )

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.INCOME,
            amount=Decimal("50000.00"),
            transaction_date="2026-07-21",
            description="Salary",
            category=Category.SALARY,
        )

    def test_filter_by_expense(self):
        response = self.client.get(
            self.url,
            {"transaction_type": TransactionType.EXPENSE},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 1)
        self.assertEqual(
            results[0]["transaction_type"],
            TransactionType.EXPENSE,
        )

    def test_filter_by_income(self):
        response = self.client.get(
            self.url,
            {"transaction_type": TransactionType.INCOME},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 1)
        self.assertEqual(
            results[0]["transaction_type"],
            TransactionType.INCOME,
        )