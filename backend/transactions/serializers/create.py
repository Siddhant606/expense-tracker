from rest_framework import serializers

from transactions.models import Transaction


class TransactionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction

        fields = (
            "transaction_type",
            "amount",
            "transaction_date",
            "description",
            "notes",
            "category",
        )

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Amount must be greater than zero."
            )

        return value