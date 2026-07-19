from transactions.services.retrieve import get_user_transaction


def delete_transaction(user, transaction_id):
    """
    Delete a transaction belonging to the authenticated user.
    """

    transaction = get_user_transaction(user, transaction_id)

    transaction.delete()