from transactions.services.retrieve import get_user_transaction


def update_transaction(user, transaction_id, validated_data):
    """
    Update a transaction belonging to the authenticated user.
    """

    transaction = get_user_transaction(user, transaction_id)

    for field, value in validated_data.items():
        setattr(transaction, field, value)

    transaction.save()

    return transaction