from decimal import Decimal
from datetime import date
from django.urls import reverse
from rest_framework import status

from transactions.models import Transaction, TransactionType, Category
from transactions.tests.base import AuthenticatedAPITestCase

class DashboardAPITest(AuthenticatedAPITestCase):

    def setUp(self):
        super().setUp()

        self.url = reverse("transaction-dashboard")

    def test_authenticated_user_can_view_dashboard(self):
        Transaction.objects.create(
        user=self.user,
        transaction_date=date.today(),
        transaction_type=TransactionType.INCOME,
        amount=Decimal("1000.00"),
        category="SALARY",
        description="Salary",
    )

        response = self.client.get(self.url)

        self.assertEqual(
        response.status_code,
        status.HTTP_200_OK,
    )

        self.assertTrue(response.data["success"])

        self.assertEqual(
        response.data["data"]["total_income"],
        "1000.00",
    )

        self.assertEqual(
        response.data["data"]["total_expense"],
        "0.00",
    )

        self.assertEqual(
        response.data["data"]["current_balance"],
        "1000.00",
    )

        self.assertEqual(
        response.data["data"]["total_transactions"],
        1,
    )

    def test_unauthenticated_user_cannot_access_dashboard(self):
        self.client.credentials()

        response = self.client.get(self.url)

        self.assertEqual(
        response.status_code,
        status.HTTP_401_UNAUTHORIZED,
    )   

    def test_dashboard_contains_only_authenticated_users_transactions(self):
        Transaction.objects.create(
        user=self.user,
        transaction_date=date.today(),
        transaction_type=TransactionType.INCOME,
        amount=Decimal("5000.00"),
        category="SALARY",
        description="Salary",
    )

        Transaction.objects.create(
        user=self.other_user,
        transaction_date=date.today(),
        transaction_type=TransactionType.INCOME,
        amount=Decimal("90000.00"),
        category="SALARY",
        description="Other User Salary",
    )

        response = self.client.get(self.url)

        data = response.data["data"]

        self.assertEqual(
        data["total_income"],
        "5000.00",
    )

        self.assertEqual(
        data["total_transactions"],
        1,
    )

    def test_dashboard_calculates_balance_correctly(self):
        Transaction.objects.create(
        user=self.user,
        transaction_date=date.today(),
        transaction_type=TransactionType.INCOME,
        amount=Decimal("10000.00"),
        category="SALARY",
        description="Salary",
    )

        Transaction.objects.create(
        user=self.user,
        transaction_date=date.today(),
        transaction_type=TransactionType.EXPENSE,
        amount=Decimal("2500.00"),
        category="FOOD",
        description="Food",
    )

        Transaction.objects.create(
        user=self.user,
        transaction_date=date.today(),
        transaction_type=TransactionType.EXPENSE,
        amount=Decimal("500.00"),
        category="TRANSPORT",
        description="Taxi",
    )

        response = self.client.get(self.url)

        data = response.data["data"]

        self.assertEqual(
        data["total_income"],
        "10000.00",
    )

        self.assertEqual(
        data["total_expense"],
        "3000.00",
    )

        self.assertEqual(
        data["current_balance"],
        "7000.00",
    )

        self.assertEqual(
        data["income_transactions"],
        1,
    )

        self.assertEqual(
        data["expense_transactions"],
        2,
    )  

    def test_empty_dashboard_returns_zero_values(self):
        response = self.client.get(self.url)

        data = response.data["data"]

        self.assertEqual(
        data["total_income"],
        "0.00",
    )

        self.assertEqual(
        data["total_expense"],
        "0.00",
    )

        self.assertEqual(
        data["current_balance"],
        "0.00",
    )

        self.assertEqual(
        data["total_transactions"],
        0,
    )

        self.assertEqual(
        data["income_transactions"],
        0,
    )

        self.assertEqual(
        data["expense_transactions"],
        0,
    )  

    def test_dashboard_returns_category_breakdown(self):
    
        Transaction.objects.create(
        user=self.user,
        transaction_type=TransactionType.EXPENSE,
        category=Category.FOOD,
        amount=Decimal("500.00"),
        transaction_date=date.today(),
        description="Groceries",
    )

        Transaction.objects.create(
        user=self.user,
        transaction_type=TransactionType.EXPENSE,
        category=Category.FOOD,
        amount=Decimal("300.00"),
        transaction_date=date.today(),
        description="Restaurant",
    )

        Transaction.objects.create(
        user=self.user,
        transaction_type=TransactionType.EXPENSE,
        category=Category.TRANSPORT,
        amount=Decimal("200.00"),
        transaction_date=date.today(),
        description="Fuel",
    )

    # Should NOT appear in expense breakdown
        Transaction.objects.create(
        user=self.user,
        transaction_type=TransactionType.INCOME,
        category=Category.SALARY,
        amount=Decimal("5000.00"),
        transaction_date=date.today(),
        description="Salary",
    )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        breakdown = response.data["data"]["expense_by_category"]

        self.assertEqual(len(breakdown), 2)

        self.assertEqual(
        breakdown[0]["category"],
        Category.FOOD,
    )
        self.assertEqual(
        Decimal(breakdown[0]["total"]),
        Decimal("800.00"),
    )

        self.assertEqual(
        breakdown[1]["category"],
        Category.TRANSPORT,
    )
        self.assertEqual(
        Decimal(breakdown[1]["total"]),
        Decimal("200.00"),
    )                     