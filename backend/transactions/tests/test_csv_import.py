from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from rest_framework import status

from transactions.models import Transaction
from transactions.tests.base import AuthenticatedAPITestCase


class CSVImportAPITest(AuthenticatedAPITestCase):
    def setUp(self):
        super().setUp()
        self.url = reverse("transaction-import-csv")

    def test_authenticated_user_can_import_csv(self):
        # Arrange
        csv_content = (
            "transaction_type,amount,transaction_date,"
            "description,notes,category\n"
            "EXPENSE,500,2026-07-20,"
            "Grocery,Weekly shopping,FOOD\n"
            "INCOME,45000,2026-07-20,"
            "Salary,July salary,SALARY\n"
        )

        csv_file = SimpleUploadedFile(
            "transactions.csv",
            csv_content.encode("utf-8"),
            content_type="text/csv",
        )

        # Act
        response = self.client.post(
            self.url,
            {"file": csv_file},
            format="multipart",
        )

        # Assert
        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.assertTrue(
            response.data["success"],
        )

        self.assertEqual(
            response.data["message"],
            "CSV processed successfully.",
        )

        self.assertEqual(
            response.data["data"]["created"],
            2,
        )

        self.assertEqual(
            Transaction.objects.count(),
            2,
        )

        self.assertEqual(
            Transaction.objects.filter(
                user=self.user,
            ).count(),
            2,
        )

def test_unauthenticated_user_cannot_import_csv(self):
    # Arrange
    self.client.credentials()

    csv_content = (
        "transaction_type,amount,transaction_date,"
        "description,notes,category\n"
        "EXPENSE,500,2026-07-20,"
        "Grocery,Weekly shopping,FOOD\n"
    )

    csv_file = SimpleUploadedFile(
        "transactions.csv",
        csv_content.encode("utf-8"),
        content_type="text/csv",
    )

    # Act
    response = self.client.post(
        self.url,
        {"file": csv_file},
        format="multipart",
    )

    # Assert
    self.assertEqual(
        response.status_code,
        status.HTTP_401_UNAUTHORIZED,
    )

    self.assertEqual(
        Transaction.objects.count(),
        0,
    )

def test_only_csv_files_are_allowed(self):
    # Arrange
    txt_file = SimpleUploadedFile(
        "transactions.txt",
        b"This is not a CSV file.",
        content_type="text/plain",
    )

    # Act
    response = self.client.post(
        self.url,
        {"file": txt_file},
        format="multipart",
    )

    # Assert
    self.assertEqual(
        response.status_code,
        status.HTTP_400_BAD_REQUEST,
    )

    self.assertEqual(
        Transaction.objects.count(),
        0,
    )

    self.assertFalse(
        response.data["success"],
    )

    self.assertIn(
        "file",
        response.data["errors"],
    )

def test_csv_with_invalid_headers_is_rejected(self):
    # Arrange
    csv_content = (
        "name,price,date\n"
        "Coffee,200,2026-07-20\n"
    )

    csv_file = SimpleUploadedFile(
        "transactions.csv",
        csv_content.encode("utf-8"),
        content_type="text/csv",
    )

    # Act
    response = self.client.post(
        self.url,
        {"file": csv_file},
        format="multipart",
    )

    # Assert
    self.assertEqual(
        response.status_code,
        status.HTTP_400_BAD_REQUEST,
    )

    self.assertEqual(
        Transaction.objects.count(),
        0,
    )

    self.assertFalse(
        response.data["success"],
    )

    self.assertIn(
        "headers",
        response.data["errors"],
    )

def test_csv_with_invalid_amount_is_rejected(self):
    # Arrange
    csv_content = (
        "transaction_type,amount,transaction_date,"
        "description,notes,category\n"
        "EXPENSE,-500,2026-07-20,"
        "Grocery,Weekly shopping,FOOD\n"
    )

    csv_file = SimpleUploadedFile(
        "transactions.csv",
        csv_content.encode("utf-8"),
        content_type="text/csv",
    )

    # Act
    response = self.client.post(
        self.url,
        {"file": csv_file},
        format="multipart",
    )

    # Assert
    self.assertEqual(
        response.status_code,
        status.HTTP_400_BAD_REQUEST,
    )

    self.assertEqual(
        Transaction.objects.count(),
        0,
    )

    self.assertFalse(
        response.data["success"],
    )

    self.assertIn(
        "row",
        response.data["errors"],
    )

    self.assertIn(
        "errors",
        response.data["errors"],
    )

def test_csv_with_invalid_date_is_rejected(self):
    # Arrange
    csv_content = (
        "transaction_type,amount,transaction_date,"
        "description,notes,category\n"
        "EXPENSE,500,invalid-date,"
        "Grocery,Weekly shopping,FOOD\n"
    )

    csv_file = SimpleUploadedFile(
        "transactions.csv",
        csv_content.encode("utf-8"),
        content_type="text/csv",
    )

    # Act
    response = self.client.post(
        self.url,
        {"file": csv_file},
        format="multipart",
    )

    # Assert
    self.assertEqual(
        response.status_code,
        status.HTTP_400_BAD_REQUEST,
    )

    self.assertEqual(
        Transaction.objects.count(),
        0,
    )

    self.assertFalse(
        response.data["success"],
    )

    self.assertIn(
        "row",
        response.data["errors"],
    )

    self.assertIn(
        "errors",
        response.data["errors"],
    )

def test_csv_import_is_atomic_when_one_row_is_invalid(self):
    # Arrange
    csv_content = (
        "transaction_type,amount,transaction_date,"
        "description,notes,category\n"
        "EXPENSE,500,2026-07-20,"
        "Grocery,Weekly shopping,FOOD\n"
        "EXPENSE,-100,2026-07-20,"
        "Invalid amount,Should fail,FOOD\n"
        "INCOME,45000,2026-07-20,"
        "Salary,July salary,SALARY\n"
    )

    csv_file = SimpleUploadedFile(
        "transactions.csv",
        csv_content.encode("utf-8"),
        content_type="text/csv",
    )

    # Act
    response = self.client.post(
        self.url,
        {"file": csv_file},
        format="multipart",
    )

    # Assert
    self.assertEqual(
        response.status_code,
        status.HTTP_400_BAD_REQUEST,
    )

    self.assertFalse(
        response.data["success"],
    )

    self.assertEqual(
        Transaction.objects.count(),
        0,
    )

    self.assertIn(
        "row",
        response.data["errors"],
    )

    self.assertIn(
        "errors",
        response.data["errors"],
    )      

def test_empty_csv_file_is_rejected(self):
    # Arrange
    csv_file = SimpleUploadedFile(
        "transactions.csv",
        b"",
        content_type="text/csv",
    )

    # Act
    response = self.client.post(
        self.url,
        {"file": csv_file},
        format="multipart",
    )

    # Assert
    self.assertEqual(
        response.status_code,
        status.HTTP_400_BAD_REQUEST,
    )

    self.assertEqual(
        Transaction.objects.count(),
        0,
    )

    self.assertFalse(
        response.data["success"],
    )

def test_csv_with_only_headers_creates_no_transactions(self):
    # Arrange
    csv_content = (
        "transaction_type,amount,transaction_date,"
        "description,notes,category\n"
    )

    csv_file = SimpleUploadedFile(
        "transactions.csv",
        csv_content.encode("utf-8"),
        content_type="text/csv",
    )

    # Act
    response = self.client.post(
        self.url,
        {"file": csv_file},
        format="multipart",
    )

    # Assert
    self.assertEqual(
        response.status_code,
        status.HTTP_200_OK,
    )

    self.assertEqual(
        response.data["data"]["created"],
        0,
    )

    self.assertEqual(
        Transaction.objects.count(),
        0,
    )                         