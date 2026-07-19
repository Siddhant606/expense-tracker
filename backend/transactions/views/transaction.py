from rest_framework import generics

from common.responses import success_response
from transactions.serializers import (
    TransactionCreateSerializer,
    TransactionReadSerializer,
)
from transactions.services import (
    create_transaction,
    get_user_transactions,
)


class TransactionListCreateView(generics.ListCreateAPIView):
    """
    GET  -> List the authenticated user's transactions.
    POST -> Create a new transaction.
    """

    def get_serializer_class(self):
        if self.request.method == "POST":
            return TransactionCreateSerializer
        return TransactionReadSerializer

    def get_queryset(self):
        return get_user_transactions(self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        transaction = create_transaction(
            user=request.user,
            validated_data=serializer.validated_data,
        )

        return success_response(
            data=TransactionReadSerializer(transaction).data,
            message="Transaction created successfully.",
            status_code=201,
        )

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()

        serializer = self.get_serializer(queryset, many=True)

        return success_response(
            data=serializer.data,
            message="Transactions retrieved successfully.",
        )