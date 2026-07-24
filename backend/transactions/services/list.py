from transactions.models import Transaction
from transactions.services.filters import apply_all_filters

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

    queryset = apply_all_filters(
    queryset,
    query_params,
)

    return queryset