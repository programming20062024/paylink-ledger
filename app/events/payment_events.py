import json
from dataclasses import dataclass, fields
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
    data = {"event_type": type(event).__name__}
    for field in fields(event):
        value = getattr(event, field.name)
        if isinstance(value, Decimal):
            value = str(value)
        elif isinstance(value, datetime):
            value = value.isoformat()
        data[field.name] = value
    return json.dumps(data)


def event_from_json(text):
    data = json.loads(text)
    event_type = data.pop("event_type", None)
    classes = {
        "PaymentCompleted": PaymentCompleted,
        "PaymentFailed": PaymentFailed,
        "PaymentUnknown": PaymentUnknown,
    }
    if event_type not in classes:
        raise ValueError(f"Unknown event type: {event_type}")
    cls = classes[event_type]
    values = {}
    for field in fields(cls):
        value = data[field.name]
        if field.type is Decimal:
            value = Decimal(value)
        elif field.type is datetime:
            value = datetime.fromisoformat(value)
        values[field.name] = value
    return cls(**values)