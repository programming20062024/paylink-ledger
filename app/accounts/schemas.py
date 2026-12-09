import uuid
from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints

Name = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=150)]
# Assumption: international format, 10-15 digits, optional leading +.
Phone = Annotated[str, StringConstraints(strip_whitespace=True, pattern=r"^\+?\d{10,15}$")]
Actor = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
Reason = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class RegisterRequest(BaseModel):
    name: Name
    phone_number: Phone


class AdminActionRequest(BaseModel):
    actor_id: Actor
    reason: Reason


class BlockRequest(AdminActionRequest):
    blocked_until: datetime | None = None


class AccountResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    account_id: uuid.UUID
    customer_id: uuid.UUID
    wallet_id: uuid.UUID
    name: str
    phone_number: str
    verification_level: str
    status: str
    blocked_until: datetime | None
    created_at: datetime


class AgentCreateRequest(BaseModel):
    name: Name
    contact_number: Phone
    actor_id: Actor


class AgentResponse(BaseModel):
    agent_id: uuid.UUID
    wallet_id: uuid.UUID
    name: str
    contact_number: str
    created_at: datetime
