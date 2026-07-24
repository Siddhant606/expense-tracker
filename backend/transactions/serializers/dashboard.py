from rest_framework import serializers

class CategoryExpenseSerializer(serializers.Serializer):
    category = serializers.CharField()
    total = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

class DashboardSerializer(serializers.Serializer):
    total_income = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    total_expense = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    current_balance = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    total_transactions = serializers.IntegerField()

    income_transactions = serializers.IntegerField()

    expense_transactions = serializers.IntegerField()
    expense_by_category = CategoryExpenseSerializer(
        many=True,
    )