from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True)
class PaymentCompleted:
    payment_id: str
    customer_id: str
    amount: Decimal
    fee: Decimal
    total: Decimal
    timestamp: datetime


@dataclass(frozen=True)
class PaymentFailed:
    payment_id: str
    customer_id: str
    reason: str
    timestamp: datetime


@dataclass(frozen=True)
class PaymentUnknown:
    payment_id: str
    customer_id: str
    reference: str
    reason: str
    timestamp: datetime


def event_to_json(event):
    raise NotImplementedError


def event_from_json(text):
    raise NotImplementedError