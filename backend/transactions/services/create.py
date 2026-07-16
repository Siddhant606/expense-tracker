from transactions.models import Transaction


def create_transaction(user, validated_data):
    """
    Create a transaction for the authenticated user.
    """

    return Transaction.objects.create(
        user=user,
        **validated_data,
    )