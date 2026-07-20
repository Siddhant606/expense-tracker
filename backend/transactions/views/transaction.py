from rest_framework import generics
from common.pagination import StandardResultsSetPagination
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
    pagination_class = StandardResultsSetPagination
    def get_serializer_class(self):
        if self.request.method == "POST":
            return TransactionCreateSerializer
        return TransactionReadSerializer

    def get_queryset(self):
        return get_user_transactions(
        user=self.request.user,
        query_params=self.request.query_params,
    )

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

        page = self.paginate_queryset(queryset)

        if page is not None:
           serializer = self.get_serializer(page, many=True)

           return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)

        return success_response(
        data=serializer.data,
        message="Transactions retrieved successfully.",
    )