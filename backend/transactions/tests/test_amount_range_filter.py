from decimal import Decimal

from django.urls import reverse

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class AmountRangeFilterAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()

        self.url = reverse("transactions")

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.EXPENSE,
            amount=Decimal("100.00"),
            transaction_date="2026-07-01",
            description="Breakfast",
            category=Category.FOOD,
        )

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.EXPENSE,
            amount=Decimal("500.00"),
            transaction_date="2026-07-15",
            description="Taxi",
            category=Category.TRANSPORT,
        )

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.EXPENSE,
            amount=Decimal("2000.00"),
            transaction_date="2026-07-20",
            description="Shopping",
            category=Category.SHOPPING,
        )

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.INCOME,
            amount=Decimal("50000.00"),
            transaction_date="2026-07-30",
            description="Salary",
            category=Category.SALARY,
        )

    def test_filter_by_min_amount(self):
        response = self.client.get(
            self.url,
            {"min_amount": "500"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 3)

    def test_filter_by_max_amount(self):
        response = self.client.get(
            self.url,
            {"max_amount": "500"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 2)

    def test_filter_by_amount_range(self):
        response = self.client.get(
            self.url,
            {
                "min_amount": "200",
                "max_amount": "3000",
            },
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 2)

        descriptions = {
            result["description"]
            for result in results
        }

        self.assertEqual(
            descriptions,
            {
                "Taxi",
                "Shopping",
            },
        )