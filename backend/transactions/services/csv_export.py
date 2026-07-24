import csv
from io import StringIO

from transactions.models import Transaction
from transactions.services.filters import apply_all_filters


def export_transactions_to_csv(
    *,
    user,
    query_params,
):
    output = StringIO()

    writer = csv.writer(output)

    writer.writerow(
        [
            "transaction_type",
            "amount",
            "transaction_date",
            "description",
            "notes",
            "category",
        ]
    )

    queryset = Transaction.objects.filter(
        user=user,
    )



    queryset = apply_all_filters(
    queryset,
    query_params,
)

    if not query_params.get("ordering"):
        queryset = queryset.order_by(
            "transaction_date",
            "id",
        )

    transactions = queryset.iterator()

    for transaction in transactions:
        writer.writerow(
            [
                transaction.transaction_type,
                transaction.amount,
                transaction.transaction_date,
                transaction.description,
                transaction.notes,
                transaction.category,
            ]
        )

    return output.getvalue()