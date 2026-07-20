from decimal import Decimal

from django.urls import reverse

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class DateRangeFilterAPITest(AuthenticatedAPITestCase):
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
            amount=Decimal("200.00"),
            transaction_date="2026-07-15",
            description="Taxi",
            category=Category.TRANSPORT,
        )

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.INCOME,
            amount=Decimal("50000.00"),
            transaction_date="2026-07-30",
            description="Salary",
            category=Category.SALARY,
        )

    def test_filter_by_start_date(self):
        response = self.client.get(
            self.url,
            {"start_date": "2026-07-15"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 2)

    def test_filter_by_end_date(self):
        response = self.client.get(
            self.url,
            {"end_date": "2026-07-15"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 2)

    def test_filter_by_date_range(self):
        response = self.client.get(
            self.url,
            {
                "start_date": "2026-07-10",
                "end_date": "2026-07-20",
            },
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 1)
        self.assertEqual(
            results[0]["description"],
            "Taxi",
        )