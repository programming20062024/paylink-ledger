import uuid
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.accounts.models import (
    ACTIVE,
    BASIC,
    BLOCKED,
    VERIFIED,
    Account,
    Agent,
    Customer,
    Wallet,
)
from app.audit.service import AuditService


class AccountNotFoundError(Exception):
    pass


class DuplicatePhoneError(Exception):
    pass


class InvalidStateError(Exception):
    """The requested change does not make sense for the current state."""


class AccountService:
    """Accounts and wallet identities. Every change is audited in the same transaction."""

    def __init__(self, session: Session):
        self.session = session
        self.audit = AuditService(session)

    def register(self, name: str, phone_number: str) -> Account:
        """Create customer + BASIC account + EGP wallet (Q4: name and phone are required)."""
        if self.session.scalar(select(Customer).where(Customer.phone_number == phone_number)):
            raise DuplicatePhoneError(phone_number)

        customer = Customer(name=name, phone_number=phone_number)
        account = Account(customer=customer, verification_level=BASIC, status=ACTIVE)
        Wallet(account=account)  # linked through the relationship; cascades on add
        self.session.add(account)
        try:
            self.session.flush()
            self.audit.log(
                actor_id=str(customer.customer_id),
                action="account.register",
                entity="account",
                entity_id=str(account.account_id),
                reason="Customer registration",
                metadata={"verification_level": BASIC},
                commit=False,
            )
            self.session.commit()
        except IntegrityError as exc:  # two requests with the same phone at the same moment
            self.session.rollback()
            raise DuplicatePhoneError(phone_number) from exc
        return account

    def get(self, account_id: uuid.UUID) -> Account:
        account = self.session.get(Account, account_id)
        if account is None:
            raise AccountNotFoundError(str(account_id))
        return account

    def verify(self, account_id: uuid.UUID, actor_id: str, reason: str) -> Account:
        """Upgrade BASIC -> VERIFIED (FR-2, simulated: an administrator does it)."""
        account = self.get(account_id)
        if account.verification_level == VERIFIED:
            raise InvalidStateError("Account is already verified")
        account.verification_level = VERIFIED
        self.audit.log(
            actor_id=actor_id,
            action="account.verify",
            entity="account",
            entity_id=str(account.account_id),
            reason=reason,
            metadata={"from": BASIC, "to": VERIFIED},
            commit=False,
        )
        self.session.commit()
        return account

    def block(
        self,
        account_id: uuid.UUID,
        actor_id: str,
        reason: str,
        blocked_until: datetime | None = None,
    ) -> Account:
        """Block an account. blocked_until=None is a manual block; a time is a timed block."""
        account = self.get(account_id)
        if account.is_blocked():
            raise InvalidStateError("Account is already blocked")
        account.status = BLOCKED
        account.blocked_until = blocked_until
        self.audit.log(
            actor_id=actor_id,
            action="account.block",
            entity="account",
            entity_id=str(account.account_id),
            reason=reason,
            metadata={"blocked_until": blocked_until.isoformat() if blocked_until else None},
            commit=False,
        )
        self.session.commit()
        return account

    def unblock(self, account_id: uuid.UUID, actor_id: str, reason: str) -> Account:
        """Unblock, including a velocity block before its 10 minutes end (decision Q13)."""
        account = self.get(account_id)
        if account.status != BLOCKED:
            raise InvalidStateError("Account is not blocked")
        account.status = ACTIVE
        account.blocked_until = None
        self.audit.log(
            actor_id=actor_id,
            action="account.unblock",
            entity="account",
            entity_id=str(account.account_id),
            reason=reason,
            commit=False,
        )
        self.session.commit()
        return account


class AgentService:
    def __init__(self, session: Session):
        self.session = session
        self.audit = AuditService(session)

    def create(self, name: str, contact_number: str, actor_id: str) -> Agent:
        agent = Agent(name=name, contact_number=contact_number)
        Wallet(agent=agent)
        self.session.add(agent)
        self.session.flush()
        self.audit.log(
            actor_id=actor_id,
            action="agent.create",
            entity="agent",
            entity_id=str(agent.agent_id),
            reason="Agent created",
            commit=False,
        )
        self.session.commit()
        return agent
