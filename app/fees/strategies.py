"""Fee calculation strategies for PayLink."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from typing import Protocol


CENT = Decimal("0.01")
ZERO = Decimal("0.00")


class FeeStrategy(Protocol):
    """Common interface implemented by fee calculation strategies."""

    def calculate(self, amount: Decimal) -> Decimal:
        """Return the fee for a positive EGP amount."""
        ...


def _validate_amount(amount: Decimal) -> None:
    """Reject invalid monetary amounts."""

    if not isinstance(amount, Decimal):
        raise TypeError(
            "amount must be a Decimal; do not use float for money"
        )

    if not amount.is_finite():
        raise ValueError("amount must be finite")

    if amount <= ZERO:
        raise ValueError("amount must be greater than zero")


def _validate_non_negative_money(
    value: Decimal,
    name: str,
) -> None:
    """Validate a configured fee or threshold."""

    if not isinstance(value, Decimal):
        raise TypeError(f"{name} must be a Decimal")

    if not value.is_finite() or value < ZERO:
        raise ValueError(
            f"{name} must be finite and non-negative"
        )


@dataclass(frozen=True)
class FixedFeeStrategy:
    """Charge one fixed fee regardless of the bill amount."""

    fee: Decimal

    def __post_init__(self) -> None:
        _validate_non_negative_money(self.fee, "fee")

    def calculate(self, amount: Decimal) -> Decimal:
        """Return the configured fixed fee."""

        _validate_amount(amount)

        return self.fee.quantize(
            CENT,
            rounding=ROUND_HALF_UP,
        )


@dataclass(frozen=True)
class PercentageFeeStrategy:
    """Calculate a percentage fee subject to a minimum."""

    rate: Decimal
    minimum_fee: Decimal

    def __post_init__(self) -> None:
        if not isinstance(self.rate, Decimal):
            raise TypeError("rate must be a Decimal")

        if not self.rate.is_finite() or self.rate < ZERO:
            raise ValueError(
                "rate must be finite and non-negative"
            )

        _validate_non_negative_money(
            self.minimum_fee,
            "minimum_fee",
        )

    def calculate(self, amount: Decimal) -> Decimal:
        """Return the percentage fee or the minimum."""

        _validate_amount(amount)

        percentage_fee = (
            amount * self.rate
        ).quantize(
            CENT,
            rounding=ROUND_HALF_UP,
        )

        minimum = self.minimum_fee.quantize(
            CENT,
            rounding=ROUND_HALF_UP,
        )

        return max(percentage_fee, minimum)


@dataclass(frozen=True)
class TieredFeeStrategy:
    """Calculate a fee based on an amount boundary."""

    boundary: Decimal
    at_or_below_fee: Decimal
    above_fee: Decimal

    def __post_init__(self) -> None:
        _validate_non_negative_money(
            self.boundary,
            "boundary",
        )

        _validate_non_negative_money(
            self.at_or_below_fee,
            "at_or_below_fee",
        )

        _validate_non_negative_money(
            self.above_fee,
            "above_fee",
        )

    def calculate(self, amount: Decimal) -> Decimal:
        """Return the fee for the amount's tier."""

        _validate_amount(amount)

        if amount <= self.boundary:
            fee = self.at_or_below_fee
        else:
            fee = self.above_fee

        return fee.quantize(
            CENT,
            rounding=ROUND_HALF_UP,
        )


@dataclass(frozen=True)
class ZeroFeeStrategy:
    """Return zero when a promotion applies."""

    def calculate(self, amount: Decimal) -> Decimal:
        """Return a zero EGP fee."""

        _validate_amount(amount)

        return ZERO


@dataclass(frozen=True)
class Promotion:
    """A date-bounded fee waiver for one biller."""

    biller_code: str
    start_date: date
    end_date: date

    def __post_init__(self) -> None:
        if not self.biller_code.strip():
            raise ValueError("biller_code must not be empty")

        if self.start_date > self.end_date:
            raise ValueError(
                "start_date must be on or before end_date"
            )

    def is_active_for(
        self,
        biller_code: str,
        on_date: date,
    ) -> bool:
        """Check whether the promotion applies."""

        return (
            biller_code.strip().upper()
            == self.biller_code.strip().upper()
            and self.start_date <= on_date <= self.end_date
        )


class FeeCalculator:
    """Choose the appropriate fee strategy for a PayLink service."""

    def __init__(self) -> None:

        fixed_fee = FixedFeeStrategy(
            Decimal("2.50")
        )

        self._strategies: dict[str, FeeStrategy] = {

            "ELECTRICITY": fixed_fee,

            "WATER": fixed_fee,

            "MOBILE": PercentageFeeStrategy(
                rate=Decimal("0.015"),
                minimum_fee=Decimal("1.00"),
            ),

            "INTERNET": TieredFeeStrategy(
                boundary=Decimal("200.00"),
                at_or_below_fee=Decimal("2.00"),
                above_fee=Decimal("4.00"),
            ),

        }

        self._zero_fee_strategy = ZeroFeeStrategy()

    def calculate(
        self,
        service: str,
        amount: Decimal,
        *,
        biller_code: str | None = None,
        promotion: Promotion | None = None,
        on_date: date | None = None,
    ) -> Decimal:
        """Calculate a service fee, applying a promotion when eligible."""

        _validate_amount(amount)

        if not isinstance(service, str):
            raise TypeError("service must be a string")

        normalized_service = service.strip().upper()

        strategy = self._strategies.get(
            normalized_service
        )

        if strategy is None:
            raise ValueError(
                f"unsupported service: {service!r}"
            )

        # Check whether an applicable promotion exists.
        if promotion is not None and biller_code is not None:

            promotion_date = (
                on_date if on_date is not None
                else date.today()
            )

            if promotion.is_active_for(
                biller_code,
                promotion_date,
            ):
                return self._zero_fee_strategy.calculate(
                    amount
                )

        # Otherwise use the normal fee strategy.
        return strategy.calculate(amount)