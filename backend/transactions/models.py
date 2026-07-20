from django.conf import settings
from django.db import models


class Category(models.TextChoices):
    FOOD = "FOOD", "Food"
    TRANSPORT = "TRANSPORT", "Transport"
    SHOPPING = "SHOPPING", "Shopping"
    HEALTH = "HEALTH", "Health"
    ENTERTAINMENT = "ENTERTAINMENT", "Entertainment"
    EDUCATION = "EDUCATION", "Education"
    BILLS = "BILLS", "Bills"
    SALARY = "SALARY", "Salary"
    OTHER = "OTHER", "Other"

class TransactionType(models.TextChoices):
    INCOME = "INCOME", "Income"
    EXPENSE = "EXPENSE", "Expense"

class Transaction(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="transactions",
    )

    transaction_type = models.CharField(
    max_length=10,
    choices=TransactionType.choices,
    default=TransactionType.EXPENSE,
)

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    transaction_date = models.DateField()

    description = models.CharField(
        max_length=255,
    )

    notes = models.TextField(
        blank=True,
    )

    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.OTHER,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = [
            "-transaction_date",
            "-created_at",
        ]

        indexes = [
            models.Index(
                fields=[
                    "user",
                    "transaction_date",
                ]
            ),
            models.Index(
                fields=[
                    "user",
                    "category",
                ]
            ),
        ]

    def __str__(self):
        return (
            f"{self.user.username} | "
            f"{self.category} | "
            f"₹{self.amount}"
        )