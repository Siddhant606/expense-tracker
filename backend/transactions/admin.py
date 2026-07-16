from django.contrib import admin

from .models import Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "amount",
        "category",
        "transaction_date",
    )

    list_filter = (
        "category",
        "transaction_date",
    )

    search_fields = (
        "description",
        "notes",
        "user__username",
    )

    ordering = (
        "-transaction_date",
    )