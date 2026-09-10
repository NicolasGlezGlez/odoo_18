from collections.abc import Iterable
from decimal import ROUND_HALF_UP, Decimal

_CURRENCY_QUANTUM = Decimal("0.01")


def apply_discount(price: float, discount_percent: float) -> float:
    """Return *price* after applying a percentage discount.

    Decimal arithmetic is used for the calculation so that the result is
    rounded in the same half-up manner normally expected for a displayed
    customer price.
    """
    discounted_price = Decimal(str(price)) * (
        Decimal("1") - Decimal(str(discount_percent)) / Decimal("100")
    )
    return float(discounted_price.quantize(_CURRENCY_QUANTUM, rounding=ROUND_HALF_UP))


def apply_bulk_discount(prices: Iterable[float], discount_percent: float) -> float:
    """Return the total of several prices after applying a discount.

    Each item is rounded as a customer-facing price before the discounted
    prices are added together.
    """
    total = sum(
        (Decimal(str(apply_discount(price, discount_percent))) for price in prices),
        Decimal("0"),
    )
    return float(total.quantize(_CURRENCY_QUANTUM, rounding=ROUND_HALF_UP))
