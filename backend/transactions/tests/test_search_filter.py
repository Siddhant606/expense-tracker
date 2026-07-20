from decimal import Decimal

from django.urls import reverse

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class SearchFilterAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()

        self.url = reverse("transactions")

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.EXPENSE,
            amount=Decimal("250.00"),
            transaction_date="2026-07-20",
            description="Lunch",
            notes="Office cafeteria",
            category=Category.FOOD,
        )

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.EXPENSE,
            amount=Decimal("500.00"),
            transaction_date="2026-07-21",
            description="Taxi",
            notes="Airport pickup",
            category=Category.TRANSPORT,
        )

        Transaction.objects.create(
            user=self.user,
            transaction_type=TransactionType.INCOME,
            amount=Decimal("50000.00"),
            transaction_date="2026-07-22",
            description="Salary",
            notes="July salary credited",
            category=Category.SALARY,
        )

    def test_search_by_description(self):
        response = self.client.get(
            self.url,
            {"search": "Lunch"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["description"], "Lunch")

    def test_search_by_notes(self):
        response = self.client.get(
            self.url,
            {"search": "Airport"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["description"], "Taxi")

    def test_search_is_case_insensitive(self):
        response = self.client.get(
            self.url,
            {"search": "salary"},
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["description"], "Salary")