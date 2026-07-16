from rest_framework import generics

from common.responses import success_response
from transactions.serializers import TransactionCreateSerializer
from transactions.services import create_transaction


class TransactionCreateView(generics.CreateAPIView):
    serializer_class = TransactionCreateSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        transaction = create_transaction(
            user=request.user,
            validated_data=serializer.validated_data,
        )

        return success_response(
            data={
                "id": transaction.id,
                "amount": str(transaction.amount),
                "transaction_date": transaction.transaction_date,
                "description": transaction.description,
                "notes": transaction.notes,
                "category": transaction.category,
            },
            message="Transaction created successfully.",
            status_code=201,
        )