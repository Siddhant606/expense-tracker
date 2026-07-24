from drf_spectacular.utils import (
    OpenApiExample,
    OpenApiParameter,
    OpenApiResponse,
    OpenApiTypes,
    extend_schema,
)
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


class TransactionListCreateView(generics.GenericAPIView):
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

    @extend_schema(
    summary="Create transaction",
    description="Create a new transaction for the authenticated user.",
    request=TransactionCreateSerializer,
    responses={
    201: OpenApiResponse(
        response=TransactionReadSerializer,
        description="Transaction created successfully.",
    ),
},
    examples=[
        OpenApiExample(
            "Expense Example",
            value={
                "amount": "1500.00",
                "transaction_date": "2026-07-21",
                "description": "Weekly grocery shopping",
                "notes": "Bought fruits and vegetables",
                "category": "FOOD",
                "transaction_type": "EXPENSE",
            },
            request_only=True,
        ),
    ],
)

    def post(self, request, *args, **kwargs):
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
    
    @extend_schema(
    summary="List transactions",
    description=(
        "Retrieve a paginated list of the authenticated user's "
        "transactions."
    ),
    parameters=[
        OpenApiParameter(
            name="search",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description=(
                "Search transactions by description or notes."
            ),
        ),
        OpenApiParameter(
            name="category",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description="Filter by transaction category.",
        ),
        OpenApiParameter(
            name="transaction_type",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description="Filter by transaction type.",
        ),
        OpenApiParameter(
            name="ordering",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description=(
                "Sort results. Example: "
                "`amount`, `-amount`, "
                "`transaction_date`, `-transaction_date`."
            ),
        ),
        OpenApiParameter(
            name="min_amount",
            type=OpenApiTypes.NUMBER,
            location=OpenApiParameter.QUERY,
            description="Minimum transaction amount.",
        ),
        OpenApiParameter(
            name="max_amount",
            type=OpenApiTypes.NUMBER,
            location=OpenApiParameter.QUERY,
            description="Maximum transaction amount.",
        ),
        OpenApiParameter(
            name="start_date",
            type=OpenApiTypes.DATE,
            location=OpenApiParameter.QUERY,
            description="Start date (YYYY-MM-DD).",
        ),
        OpenApiParameter(
            name="end_date",
            type=OpenApiTypes.DATE,
            location=OpenApiParameter.QUERY,
            description="End date (YYYY-MM-DD).",
        ),
    ],
    responses={
    200: OpenApiResponse(
        response=TransactionReadSerializer,
        description="Transactions retrieved successfully.",
    ),
}
)
    
    def get(self, request, *args, **kwargs):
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