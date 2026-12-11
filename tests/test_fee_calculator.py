"""Test-first fee scenarios for PayLink."""

from datetime import date
from decimal import Decimal

import pytest

from app.fees.strategies import FeeCalculator, Promotion


@pytest.fixture
def calculator() -> FeeCalculator:
    return FeeCalculator()


def test_fixed_fee_for_electricity_and_water(
    calculator: FeeCalculator,
) -> None:
    """Electricity and water both have a fixed fee of EGP 2.50."""

    assert calculator.calculate(
        "ELECTRICITY",
        Decimal("350.00")
    ) == Decimal("2.50")

    assert calculator.calculate(
        "WATER",
        Decimal("120.00")
    ) == Decimal("2.50")


def test_mobile_percentage_fee_has_a_minimum(
    calculator: FeeCalculator,
) -> None:
    """Mobile fee is 1.5%, but never less than EGP 1.00."""

    assert calculator.calculate(
        "MOBILE",
        Decimal("50.00")
    ) == Decimal("1.00")

    assert calculator.calculate(
        "MOBILE",
        Decimal("100.00")
    ) == Decimal("1.50")


def test_internet_fee_at_or_below_200(
    calculator: FeeCalculator,
) -> None:
    """Internet bills in the lower tier are charged EGP 2.00."""

    assert calculator.calculate(
        "INTERNET",
        Decimal("150.00")
    ) == Decimal("2.00")


def test_internet_fee_above_200(
    calculator: FeeCalculator,
) -> None:
    """Internet bills above the boundary are charged EGP 4.00."""

    assert calculator.calculate(
        "INTERNET",
        Decimal("250.00")
    ) == Decimal("4.00")


def test_active_promotion_waives_fee_for_selected_biller(
    calculator: FeeCalculator,
) -> None:
    """A current promotion waives fees only for its selected biller."""

    promotion = Promotion(
        biller_code="ELECTROCO",
        start_date=date(2026, 12, 1),
        end_date=date(2026, 12, 31),
    )

    assert calculator.calculate(
        "ELECTRICITY",
        Decimal("350.00"),
        biller_code="ELECTROCO",
        promotion=promotion,
        on_date=date(2026, 12, 9),
    ) == Decimal("0.00")

    assert calculator.calculate(
        "ELECTRICITY",
        Decimal("350.00"),
        biller_code="OTHER-BILLER",
        promotion=promotion,
        on_date=date(2026, 12, 9),
    ) == Decimal("2.50")


@pytest.mark.parametrize(
    ("amount", "expected_fee"),
    [
        (Decimal("199.99"), Decimal("2.00")),
        (Decimal("200.00"), Decimal("2.00")),
        (Decimal("200.01"), Decimal("4.00")),
    ],
    ids=[
        "just-below-200",
        "exactly-200",
        "just-above-200",
    ],
)
def test_internet_fee_boundary(
    calculator: FeeCalculator,
    amount: Decimal,
    expected_fee: Decimal,
) -> None:
    """The EGP 200.00 amount belongs to the lower internet-fee tier."""

    assert calculator.calculate(
        "INTERNET",
        amount
    ) == expected_fee