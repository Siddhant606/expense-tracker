from decimal import Decimal

from django.urls import reverse
from rest_framework import status

from transactions.models import (
    Category,
    Transaction,
    TransactionType,
)
from transactions.tests.base import AuthenticatedAPITestCase


class TransactionPaginationAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()

        for i in range(15):
            Transaction.objects.create(
                user=self.user,
                amount=Decimal("100.00"),
                transaction_date="2026-07-20",
                description=f"Transaction {i}",
                category=Category.OTHER,
            )

    def test_default_page_size(self):
        url = reverse("transactions")

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.assertEqual(
            len(response.data["data"]["results"]),
            10,
        )

        self.assertEqual(
            response.data["data"]["count"],
            15,
        )

    def test_custom_page_size(self):
        url = reverse("transactions")

        response = self.client.get(
            url,
            {"page_size": 5},
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.assertEqual(
            len(response.data["data"]["results"]),
            5,
        )

    def test_second_page(self):
        url = reverse("transactions")

        response = self.client.get(
            url,
            {"page": 2},
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.assertEqual(
            len(response.data["data"]["results"]),
            5,
        )