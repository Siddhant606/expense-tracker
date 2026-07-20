from transactions.models import Transaction
from transactions.services.filters import (
    apply_category_filter,
    apply_transaction_type_filter,
    apply_date_range_filter,
    apply_amount_range_filter,
    apply_search_filter,
    apply_ordering,
)

def get_user_transactions(user, query_params=None):
    """
    Return transactions belonging to the authenticated user,
    applying any supported filters.
    """

    queryset = (
        Transaction.objects
        .filter(user=user)
        .order_by("-transaction_date", "-id")
    )

    if query_params is None:
        return queryset

    queryset = apply_category_filter(
        queryset,
        query_params,
    )

    queryset = apply_transaction_type_filter(
        queryset,
        query_params,
)
    queryset = apply_date_range_filter(
    queryset,
    query_params,
)
    queryset = apply_amount_range_filter(
    queryset,
    query_params,
)
    queryset = apply_search_filter(
    queryset,
    query_params,
)
    queryset = apply_ordering(
    queryset,
    query_params,
)

    return queryset