import csv
from io import StringIO
from datetime import datetime
from rest_framework import serializers
from django.db import transaction
from transactions.models import Transaction
from transactions.serializers import TransactionCreateSerializer

EXPECTED_HEADERS = [
    "transaction_type",
    "amount",
    "transaction_date",
    "description",
    "notes",
    "category",
]

def _read_csv(csv_file):
    """
    Read the uploaded CSV file and return a list of dictionaries.
    """
    decoded_file = csv_file.read().decode("utf-8")

    reader = csv.DictReader(StringIO(decoded_file))

    return list(reader)

from rest_framework import serializers


def _validate_headers(rows):
    """
    Validate that the uploaded CSV contains the expected headers.
    """
    if not rows:
        raise serializers.ValidationError(
            "The uploaded CSV file is empty."
        )

    actual_headers = list(rows[0].keys())

    if actual_headers != EXPECTED_HEADERS:
        raise serializers.ValidationError(
            {
                "headers": (
                    f"Invalid CSV headers. "
                    f"Expected: {EXPECTED_HEADERS}"
                )
            }
        )
def _normalize_date(date_string):
    """
    Convert supported date formats to YYYY-MM-DD.
    """
    formats = (
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%d-%m-%Y",
    )

    for fmt in formats:
        try:
            return datetime.strptime(
                date_string.strip(),
                fmt,
            ).date().isoformat()
        except ValueError:
            continue

    raise serializers.ValidationError(
        {
            "transaction_date": (
                "Unsupported date format. "
                "Use YYYY-MM-DD, DD/MM/YYYY or DD-MM-YYYY."
            )
        }
    )

def _bulk_create_transactions(transactions):
    """
    Save all validated transactions in a single database query.
    """
    Transaction.objects.bulk_create(transactions)    
    
def _build_transactions(*, user, rows):
    """
    Validate each CSV row and build Transaction instances.
    """
    transactions = []

    for index, row in enumerate(rows, start=2):
        row["transaction_date"] = _normalize_date(
    row["transaction_date"]
)
        serializer = TransactionCreateSerializer(data=row)

        if not serializer.is_valid():
            raise serializers.ValidationError(
                {
                    "row": index,
                    "errors": serializer.errors,
                }
            )

        transactions.append(
            Transaction(
                user=user,
                **serializer.validated_data,
            )
        )

    return transactions 

def import_transactions_from_csv(*, user, csv_file):
    rows = _read_csv(csv_file)

    _validate_headers(rows)

    transactions = _build_transactions(
        user=user,
        rows=rows,
    )

    with transaction.atomic():
        _bulk_create_transactions(transactions)

    return {
        "created": len(transactions),
    }