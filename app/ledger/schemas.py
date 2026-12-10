import uuid
from datetime import datetime
from decimal import Decimal
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

Amount = Annotated[Decimal, Field(gt=0, max_digits=16, decimal_places=2)]


class TopUpRequest(BaseModel):
    amount: Amount
    method: Literal["CARD", "CASH"]
    card_token: str | None = Field(default=None, max_length=100)  # CARD: simulated gateway token
    agent_id: uuid.UUID | None = None  # CASH: the agent who took the cash


class TopUpResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    top_up_id: uuid.UUID
    wallet_id: uuid.UUID
    amount: Decimal
    method: str
    status: str
    failure_reason: str | None
    agent_id: uuid.UUID | None
    created_at: datetime


class BalanceResponse(BaseModel):
    wallet_id: uuid.UUID
    currency: str = "EGP"
    available: Decimal
    held: Decimal


class LedgerEntryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    entry_id: uuid.UUID
    entry_type: str
    balance_type: str
    amount: Decimal
    description: str
    payment_id: uuid.UUID | None
    top_up_id: uuid.UUID | None
    created_at: datetime
