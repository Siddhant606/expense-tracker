from transactions.models import Transaction


def get_user_transactions(user):
    """
    Return all transactions belonging to the authenticated user.
    """

    return (
        Transaction.objects
        .filter(user=user)
        .order_by("-transaction_date", "-id")
    )