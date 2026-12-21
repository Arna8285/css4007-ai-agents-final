
import math


def validate_number(value: float, name: str) -> None:
    """Проверяет корректность неотрицательного числа."""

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
    savings_goal: float,
    current_savings: float = 0
) -> dict:
    """Проверяет достижимость финансовой цели с учётом текущих накоплений."""

    validate_number(monthly_savings, "Monthly savings")
    validate_months(months)
    validate_number(savings_goal, "Savings goal")
    validate_number(current_savings, "Current savings")

    additional_savings = monthly_savings * months
    total_savings = current_savings + additional_savings
    achievable = total_savings >= savings_goal

    return {
        "current_savings": current_savings,
        "monthly_savings": monthly_savings,
        "months": months,
        "additional_savings": additional_savings,
        "total_savings": total_savings,
        "savings_goal": savings_goal,
        "achievable": achievable
    }


def evaluate_purchase(
    current_savings: float,
    monthly_savings: float,
    months: int,
    purchase_cost: float,
    savings_goal: float
) -> dict:
    """Оценивает покупку с учётом финансовой цели."""

    validate_number(current_savings, "Current savings")
    validate_number(monthly_savings, "Monthly savings")
    validate_months(months)
    validate_number(purchase_cost, "Purchase cost")
    validate_number(savings_goal, "Savings goal")

    savings_after_purchase = current_savings - purchase_cost

    projected_savings = (
        savings_after_purchase + monthly_savings * months
    )

    return {
        "current_savings": current_savings,
        "purchase_cost": purchase_cost,
        "savings_after_purchase": savings_after_purchase,
        "projected_savings": projected_savings,
        "savings_goal": savings_goal,
        "achievable": projected_savings >= savings_goal
    }

