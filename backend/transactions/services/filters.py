from datetime import datetime
from django.db.models import Q
def apply_category_filter(queryset, query_params):
    """
    Apply category filtering if requested.
    """

    category = query_params.get("category")

    if category:
        queryset = queryset.filter(category=category)

    return queryset

def apply_transaction_type_filter(queryset, query_params):
    """
    Apply transaction type filtering if requested.
    """

    transaction_type = query_params.get("transaction_type")

    if transaction_type:
        queryset = queryset.filter(
            transaction_type=transaction_type
        )

    return queryset

def apply_date_range_filter(queryset, query_params):
    start_date = query_params.get("start_date")
    end_date = query_params.get("end_date")

    if start_date:
        queryset = queryset.filter(
            transaction_date__gte=start_date,
        )

    if end_date:
        queryset = queryset.filter(
            transaction_date__lte=end_date,
        )
    return queryset    

def apply_amount_range_filter(queryset, query_params):
    min_amount = query_params.get("min_amount")
    max_amount = query_params.get("max_amount")

    if min_amount:
        queryset = queryset.filter(
            amount__gte=min_amount,
        )

    if max_amount:
        queryset = queryset.filter(
            amount__lte=max_amount,
        )

    return queryset

def apply_search_filter(queryset, query_params):
    search = query_params.get("search")

    if search:
        queryset = queryset.filter(
            Q(description__icontains=search)
            | Q(notes__icontains=search)
        )

    return queryset

def apply_ordering(queryset, query_params):
    ordering = query_params.get("ordering")

    allowed_fields = {
        "amount",
        "-amount",
        "transaction_date",
        "-transaction_date",
        "created_at",
        "-created_at",
    }

    if ordering in allowed_fields:
        queryset = queryset.order_by(ordering)

    return queryset

def apply_all_filters(queryset, query_params):
    queryset = apply_category_filter(
        queryset,
        query_params,
    )

    queryset = apply_transaction_type_filter(
        queryset,
        query_params,
    )

    queryset = apply_date_range_filter(
        queryset,
        query_params,
    )

    queryset = apply_amount_range_filter(
        queryset,
        query_params,
    )

    queryset = apply_search_filter(
        queryset,
        query_params,
    )

    queryset = apply_ordering(
        queryset,
        query_params,
    )

    return queryset