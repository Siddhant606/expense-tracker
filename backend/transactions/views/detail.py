from rest_framework import generics

from common.responses import success_response
from transactions.serializers import (
    TransactionCreateSerializer,
    TransactionReadSerializer,
)
from transactions.services import (
    delete_transaction,
    get_user_transaction,
    update_transaction,
)


class TransactionDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    -> Retrieve a transaction
    PUT    -> Update a transaction
    PATCH  -> Partially update a transaction
    """

    def get_object(self):
        return get_user_transaction(
            user=self.request.user,
            transaction_id=self.kwargs["pk"],
        )

    def get_serializer_class(self):
        if self.request.method in ("PUT", "PATCH"):
            return TransactionCreateSerializer
        return TransactionReadSerializer

    def retrieve(self, request, *args, **kwargs):
        transaction = self.get_object()

        serializer = TransactionReadSerializer(transaction)

        return success_response(
            data=serializer.data,
            message="Transaction retrieved successfully.",
        )

    def update(self, request, *args, **kwargs):
        transaction = self.get_object()

        serializer = self.get_serializer(
            transaction,
            data=request.data,
            partial=(request.method == "PATCH"),
        )

        serializer.is_valid(raise_exception=True)

        transaction = update_transaction(
            user=request.user,
            transaction_id=transaction.id,
            validated_data=serializer.validated_data,
        )

        return success_response(
            data=TransactionReadSerializer(transaction).data,
            message="Transaction updated successfully.",
        )
    
    def destroy(self, request, *args, **kwargs):
        transaction = self.get_object()

        delete_transaction(
        user=request.user,
        transaction_id=transaction.id,
    )

        return success_response(
        data=None,
        message="Transaction deleted successfully.",
    )