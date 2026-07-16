from django.urls import path

from transactions.views import TransactionCreateView

urlpatterns = [
    path("", TransactionCreateView.as_view(), name="transaction-create"),
]