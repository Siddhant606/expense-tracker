from decimal import Decimal

from django.urls import reverse
from rest_framework import status

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class TransactionCategoryFilterAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()

        Transaction.objects.create(
            user=self.user,
            amount=Decimal("200.00"),
            transaction_date="2026-07-20",
            description="Pizza",
            category=Category.FOOD,
        )

        Transaction.objects.create(
            user=self.user,
            amount=Decimal("500.00"),
            transaction_date="2026-07-20",
            description="Netflix",
            category=Category.ENTERTAINMENT,
        )

    def test_filter_by_category(self):
        url = reverse("transactions")

        response = self.client.get(
            url,
            {"category": Category.FOOD},
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 1)

        self.assertEqual(
            results[0]["category"],
            Category.FOOD,
        )

    def test_invalid_category_returns_empty_list(self):
        url = reverse("transactions")

        response = self.client.get(
            url,
            {"category": "INVALID"},
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        results = response.data["data"]["results"]

        self.assertEqual(len(results), 0)