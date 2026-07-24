from django.db.models import Count, Sum
from django.db.models.functions import Coalesce
from decimal import Decimal
from django.db.models import DecimalField, Value
from transactions.models import (
    Transaction,
    TransactionType,
)


def get_dashboard_data(*, user):
    queryset = Transaction.objects.filter(
        user=user,
    )

    total_income = (
        queryset.filter(
            transaction_type=TransactionType.INCOME,
        ).aggregate(
            total=Coalesce(
    Sum("amount"),
    Value(
        Decimal("0.00"),
        output_field=DecimalField(
            max_digits=12,
            decimal_places=2,
        ),
    ),
),
        )["total"]
    )

    total_expense = (
        queryset.filter(
            transaction_type=TransactionType.EXPENSE,
        ).aggregate(
            total=Coalesce(
    Sum("amount"),
    Value(
        Decimal("0.00"),
        output_field=DecimalField(
            max_digits=12,
            decimal_places=2,
        ),
    ),
),
        )["total"]
    )

    summary = queryset.aggregate(
        total_transactions=Count("id"),
    )

    expense_by_category = (
    queryset.filter(
        transaction_type=TransactionType.EXPENSE,
    )
    .values("category")
    .annotate(
        total=Sum("amount"),
    )
    .order_by("-total")
)

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "current_balance": total_income - total_expense,
        "total_transactions": summary["total_transactions"],
        "income_transactions": queryset.filter(
            transaction_type=TransactionType.INCOME,
        ).count(),
        "expense_transactions": queryset.filter(
            transaction_type=TransactionType.EXPENSE,
        ).count(),
        "expense_by_category": list(
        expense_by_category,
    ),
    }