from decimal import Decimal

from django.urls import reverse

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class OrderingFilterAPITest(AuthenticatedAPITestCase):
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

    def test_order_by_amount_ascending(self):
        response = self.client.get(
            self.url,
            {"ordering": "amount"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        descriptions = [item["description"] for item in results]

        self.assertEqual(
            descriptions,
            [
                "Breakfast",
                "Taxi",
                "Shopping",
                "Salary",
            ],
        )

    def test_order_by_amount_descending(self):
        response = self.client.get(
            self.url,
            {"ordering": "-amount"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        descriptions = [item["description"] for item in results]

        self.assertEqual(
            descriptions,
            [
                "Salary",
                "Shopping",
                "Taxi",
                "Breakfast",
            ],
        )

    def test_order_by_date_ascending(self):
        response = self.client.get(
            self.url,
            {"ordering": "transaction_date"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        descriptions = [item["description"] for item in results]

        self.assertEqual(
            descriptions,
            [
                "Breakfast",
                "Taxi",
                "Shopping",
                "Salary",
            ],
        )

    def test_order_by_date_descending(self):
        response = self.client.get(
            self.url,
            {"ordering": "-transaction_date"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        descriptions = [item["description"] for item in results]

        self.assertEqual(
            descriptions,
            [
                "Salary",
                "Shopping",
                "Taxi",
                "Breakfast",
            ],
        )