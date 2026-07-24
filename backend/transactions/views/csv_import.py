from drf_spectacular.utils import extend_schema
from rest_framework import generics, status

from common.responses import success_response
from transactions.serializers import CSVImportSerializer
from transactions.services.csv_import import (
    import_transactions_from_csv,
)


class CSVImportView(generics.GenericAPIView):
    serializer_class = CSVImportSerializer

    @extend_schema(
        summary="Import transactions from CSV",
        description="Upload a CSV file containing transactions.",
    )
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = import_transactions_from_csv(
            user=request.user,
            csv_file=serializer.validated_data["file"],
        )

        return success_response(
            message="CSV processed successfully.",
            data=result,
            status_code=status.HTTP_200_OK,
        )