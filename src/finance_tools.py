
import math


def validate_number(value: float, name: str) -> None:
    """Проверяет, что значение является корректным неотрицательным числом."""

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number.")

    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number.")

    if value < 0:
        raise ValueError(f"{name} cannot be negative.")


def validate_months(months: int) -> None:
    """Проверяет количество месяцев."""

    if isinstance(months, bool) or not isinstance(months, int):
        raise ValueError("Months must be an integer.")

    if months <= 0:
        raise ValueError("Months must be greater than zero.")


def calculate_monthly_savings(income: float, expenses: float) -> dict:
    """Рассчитывает ежемесячные накопления."""

    validate_number(income, "Income")
    validate_number(expenses, "Expenses")

    savings = income - expenses

    return {
        "income": income,
        "expenses": expenses,
        "monthly_savings": savings
    }


def project_savings(monthly_savings: float, months: int) -> dict:
    """Рассчитывает накопления за указанное количество месяцев."""

    validate_number(monthly_savings, "Monthly savings")
    validate_months(months)

    total_savings = monthly_savings * months

    return {
        "monthly_savings": monthly_savings,
        "months": months,
        "total_savings": total_savings
    }


def check_savings_goal(
    monthly_savings: float,
    months: int,
    savings_goal: float
) -> dict:
    """Проверяет достижимость финансовой цели."""

    validate_number(monthly_savings, "Monthly savings")
    validate_months(months)
    validate_number(savings_goal, "Savings goal")

    total_savings = monthly_savings * months
    achievable = total_savings >= savings_goal

    return {
        "total_savings": total_savings,
        "savings_goal": savings_goal,
        "achievable": achievable
    }
