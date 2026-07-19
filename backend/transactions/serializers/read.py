from rest_framework import serializers

from transactions.models import Transaction


class TransactionReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction

        fields = (
            "id",
            "amount",
            "transaction_date",
            "description",
            "notes",
            "category",
        )

        read_only_fields = fields