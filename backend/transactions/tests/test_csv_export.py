from django.urls import reverse
from rest_framework import status
from django.contrib.auth import get_user_model

from transactions.models import (
    Category,
    Transaction,
)
from transactions.tests.base import AuthenticatedAPITestCase


class CSVExportAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()

        self.url = reverse("transaction-export-csv")

    def test_authenticated_user_can_export_csv(self):
        # Arrange
        Transaction.objects.create(
            user=self.user,
            transaction_type="EXPENSE",
            amount="500.00",
            transaction_date="2026-07-20",
            description="Groceries",
            notes="Weekly shopping",
            category=Category.FOOD,
        )

        # Act
        response = self.client.get(self.url)

        # Assert
        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.assertEqual(
            response["Content-Type"],
            "text/csv",
        )

        self.assertIn(
            "attachment",
            response["Content-Disposition"],
        )

        content = response.content.decode("utf-8")

        self.assertIn(
            "transaction_type,amount,transaction_date,description,notes,category",
            content,
        )

        self.assertIn(
            "Groceries",
            content,
        )

        self.assertIn(
            "500.00",
            content,
        )

    def test_unauthenticated_user_cannot_export_csv(self):
    # Arrange
        self.client.credentials()

    # Act
        response = self.client.get(self.url)

    # Assert
        self.assertEqual(
        response.status_code,
        status.HTTP_401_UNAUTHORIZED,
    )

    def test_export_contains_only_authenticated_users_transactions(self):
    # Arrange
        another_user = get_user_model().objects.create_user(
        username="anotheruser",
        email="another@example.com",
        password="Password@123",
    )

        Transaction.objects.create(
        user=self.user,
        transaction_type="EXPENSE",
        amount="500.00",
        transaction_date="2026-07-20",
        description="My Transaction",
        category=Category.FOOD,
    )

        Transaction.objects.create(
        user=another_user,
        transaction_type="EXPENSE",
        amount="999.00",
        transaction_date="2026-07-20",
        description="Other User Transaction",
        category=Category.FOOD,
    )

    # Act
        response = self.client.get(self.url)

        content = response.content.decode("utf-8")

    # Assert
        self.assertIn(
        "My Transaction",
        content,
    )

        self.assertNotIn(
        "Other User Transaction",
        content,
    )

    def test_export_with_no_transactions_contains_only_header(self):
    # Act
        response = self.client.get(self.url)

        content = response.content.decode("utf-8")

    # Assert
        self.assertEqual(
        response.status_code,
        status.HTTP_200_OK,
    )

        expected = (
        "transaction_type,amount,transaction_date,"
        "description,notes,category"
    )

        self.assertIn(
        expected,
        content,
    )

        self.assertEqual(
        len(content.strip().splitlines()),
        1,
    )            