from django.urls import path

from transactions.views import (
    CSVImportView,
    CSVExportView,
    TransactionListCreateView,
    TransactionDetailView,
    DashboardView
)

urlpatterns = [
    path(
        "",
        TransactionListCreateView.as_view(),
        name="transactions",
    ),
    path(
    "dashboard/",
    DashboardView.as_view(),
    name="transaction-dashboard",
),
    path(
    "import-csv/",
    CSVImportView.as_view(),
    name="transaction-import-csv",
),
    path(
    "export-csv/",
    CSVExportView.as_view(),
    name="transaction-export-csv",
),
    path(
        "<int:pk>/",
        TransactionDetailView.as_view(),
        name="transaction-detail",
    ),
]