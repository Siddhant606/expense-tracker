from django.shortcuts import get_object_or_404

from transactions.models import Transaction


def get_user_transaction(user, transaction_id):
    """
    Return a single transaction belonging to the authenticated user.
    Raise 404 if it doesn't exist or doesn't belong to the user.
    """

    return get_object_or_404(
        Transaction,
        id=transaction_id,
        user=user,
    )