from django.http import HttpResponse
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from transactions.services.csv_export import (
    export_transactions_to_csv,
)
from drf_spectacular.utils import (
    OpenApiParameter,
    OpenApiResponse,
    OpenApiTypes,
    extend_schema,
)


class CSVExportView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
    summary="Export transactions as CSV",
    description=(
        "Exports the authenticated user's transactions "
        "as a downloadable CSV file. "
        "Supports the same filtering options as the "
        "transaction list endpoint."
    ),
    parameters=[
        OpenApiParameter(
            name="category",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description="Filter by category",
        ),
        OpenApiParameter(
            name="transaction_type",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description="Filter by transaction type",
        ),
        OpenApiParameter(
            name="search",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description="Search description and notes",
        ),
        OpenApiParameter(
            name="start_date",
            type=OpenApiTypes.DATE,
            location=OpenApiParameter.QUERY,
        ),
        OpenApiParameter(
            name="end_date",
            type=OpenApiTypes.DATE,
            location=OpenApiParameter.QUERY,
        ),
        OpenApiParameter(
            name="min_amount",
            type=OpenApiTypes.DECIMAL,
            location=OpenApiParameter.QUERY,
        ),
        OpenApiParameter(
            name="max_amount",
            type=OpenApiTypes.DECIMAL,
            location=OpenApiParameter.QUERY,
        ),
        OpenApiParameter(
            name="ordering",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description=(
                "amount, -amount, "
                "transaction_date, -transaction_date, "
                "created_at, -created_at"
            ),
        ),
    ],
    responses={
        200: OpenApiResponse(
            description="CSV file generated successfully."
        ),
    },
)
    def get(self, request):
        csv_content = export_transactions_to_csv(
    user=request.user,
    query_params=request.query_params,
)

        response = HttpResponse(
            csv_content,
            content_type="text/csv",
        )

        response["Content-Disposition"] = (
            'attachment; filename="transactions.csv"'
        )

        return response