import uuid
from datetime import datetime, timezone

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

BASIC = "BASIC"
VERIFIED = "VERIFIED"
ACTIVE = "ACTIVE"
BLOCKED = "BLOCKED"


def _now() -> datetime:
    return datetime.now(timezone.utc)


class Customer(Base):
    __tablename__ = "customers"

    customer_id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    phone_number: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=_now
    )

    account: Mapped["Account"] = relationship(back_populates="customer", uselist=False)


class Account(Base):
    __tablename__ = "accounts"
    __table_args__ = (
        CheckConstraint("verification_level IN ('BASIC', 'VERIFIED')", name="ck_accounts_level"),
        CheckConstraint("status IN ('ACTIVE', 'BLOCKED')", name="ck_accounts_status"),
    )

    account_id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    customer_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("customers.customer_id"), nullable=False, unique=True
    )
    # ER: FK to payment_limit_policies (owned by Person 3). The FK is added when that table exists.
    policy_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, nullable=True)
    verification_level: Mapped[str] = mapped_column(String(20), nullable=False, default=BASIC)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default=ACTIVE)
    blocked_until: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=_now
    )

    customer: Mapped[Customer] = relationship(back_populates="account")
    wallet: Mapped["Wallet"] = relationship(back_populates="account", uselist=False)

    def is_blocked(self, now: datetime | None = None) -> bool:
        """True while the account cannot pay: manual block, or a timed block not yet expired."""
        if self.status != BLOCKED:
            return False
        if self.blocked_until is None:
            return True
        until = self.blocked_until
        if until.tzinfo is None:  # SQLite returns naive datetimes
            until = until.replace(tzinfo=timezone.utc)
        return until > (now or _now())


class Agent(Base):
    __tablename__ = "agents"

    agent_id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    contact_number: Mapped[str] = mapped_column(String(20), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=_now
    )

    wallet: Mapped["Wallet"] = relationship(back_populates="agent", uselist=False)


class Wallet(Base):
    """Identity of a wallet only. Balances are derived from ledger entries (Phase 3)."""

    __tablename__ = "wallets"
    __table_args__ = (
        CheckConstraint(
            "(account_id IS NULL) <> (agent_id IS NULL)", name="ck_wallets_one_owner"
        ),
        CheckConstraint("currency = 'EGP'", name="ck_wallets_currency"),
    )

    wallet_id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    account_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("accounts.account_id"), nullable=True, unique=True
    )
    agent_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("agents.agent_id"), nullable=True, unique=True
    )
    currency: Mapped[str] = mapped_column(String(3), nullable=False, default="EGP")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=_now
    )

    account: Mapped[Account | None] = relationship(back_populates="wallet")
    agent: Mapped[Agent | None] = relationship(back_populates="wallet")
