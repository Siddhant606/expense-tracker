from drf_spectacular.utils import extend_schema
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from common.responses import success_response
from transactions.serializers.dashboard import DashboardSerializer
from transactions.services.dashboard import get_dashboard_data


class DashboardView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = DashboardSerializer

    @extend_schema(
        summary="Dashboard analytics",
        description="Returns aggregated statistics for the authenticated user.",
        responses=DashboardSerializer,
    )
    def get(self, request):
        data = get_dashboard_data(
            user=request.user,
        )

        serializer = self.get_serializer(data)

        return success_response(
            message="Dashboard data retrieved successfully.",
            data=serializer.data,
        )