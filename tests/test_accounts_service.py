from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError

from app.accounts.models import ACTIVE, BASIC, BLOCKED, VERIFIED, Account, Wallet
from app.accounts.service import (
    AccountNotFoundError,
    AccountService,
    AgentService,
    DuplicatePhoneError,
    InvalidStateError,
)
from app.audit.models import AuditLog


def _audit_actions(session):
    return [a.action for a in session.scalars(select(AuditLog).order_by(AuditLog.id))]


def test_register_creates_basic_active_account_with_egp_wallet(session):
    # Act
    account = AccountService(session).register("Youssef", "+201000000001")
    # Assert
    assert account.verification_level == BASIC
    assert account.status == ACTIVE
    assert account.wallet.currency == "EGP"
    assert account.wallet.agent_id is None
    assert account.customer.phone_number == "+201000000001"


def test_register_writes_one_audit_record(session):
    AccountService(session).register("Youssef", "+201000000001")
    assert _audit_actions(session) == ["account.register"]


def test_register_rejects_duplicate_phone_and_creates_nothing(session):
    service = AccountService(session)
    service.register("A", "+201000000001")
    with pytest.raises(DuplicatePhoneError):
        service.register("B", "+201000000001")
    assert session.scalar(select(func.count()).select_from(Account)) == 1
    assert _audit_actions(session) == ["account.register"]


def test_verify_upgrades_level_and_audits_with_reason(session):
    service = AccountService(session)
    account = service.register("A", "+201000000001")
    # Act
    service.verify(account.account_id, "admin-1", "ID checked (simulated)")
    # Assert
    assert account.verification_level == VERIFIED
    record = session.scalars(select(AuditLog).where(AuditLog.action == "account.verify")).one()
    assert record.actor_id == "admin-1"
    assert record.reason == "ID checked (simulated)"
    assert record.extra_data == {"from": BASIC, "to": VERIFIED}


def test_verify_twice_is_rejected(session):
    service = AccountService(session)
    account = service.register("A", "+201000000001")
    service.verify(account.account_id, "admin-1", "ok")
    with pytest.raises(InvalidStateError):
        service.verify(account.account_id, "admin-1", "again")


def test_unknown_account_raises_not_found(session):
    import uuid

    with pytest.raises(AccountNotFoundError):
        AccountService(session).get(uuid.uuid4())


def test_block_then_unblock_changes_status_and_audits_both(session):
    service = AccountService(session)
    account = service.register("A", "+201000000001")
    # Act + Assert
    service.block(account.account_id, "support-1", "Suspicious activity")
    assert account.status == BLOCKED
    assert account.is_blocked() is True
    service.unblock(account.account_id, "support-1", "Problem solved")
    assert account.status == ACTIVE
    assert account.is_blocked() is False
    assert _audit_actions(session)[-2:] == ["account.block", "account.unblock"]


def test_block_twice_and_unblock_when_active_are_rejected(session):
    service = AccountService(session)
    account = service.register("A", "+201000000001")
    with pytest.raises(InvalidStateError):
        service.unblock(account.account_id, "s", "nothing to unblock")
    service.block(account.account_id, "s", "x")
    with pytest.raises(InvalidStateError):
        service.block(account.account_id, "s", "again")


def test_timed_block_expires_by_itself(session):
    service = AccountService(session)
    account = service.register("A", "+201000000001")
    until = datetime.now(timezone.utc) + timedelta(minutes=10)
    service.block(account.account_id, "System", "Velocity rule", blocked_until=until)
    now = datetime.now(timezone.utc)
    assert account.is_blocked(now) is True  # 5 minutes later it is still blocked
    assert account.is_blocked(now + timedelta(minutes=5)) is True
    assert account.is_blocked(now + timedelta(minutes=11)) is False  # after 10 minutes it ends


def test_blocked_account_can_be_unblocked_before_timer_ends(session):
    service = AccountService(session)
    account = service.register("A", "+201000000001")
    until = datetime.now(timezone.utc) + timedelta(minutes=10)
    service.block(account.account_id, "System", "Velocity rule", blocked_until=until)
    service.unblock(account.account_id, "support-1", "Customer confirmed")  # decision Q13
    assert account.is_blocked() is False
    assert account.blocked_until is None


def test_create_agent_makes_agent_wallet_and_audit(session):
    agent = AgentService(session).create("Shop 1", "+201000000009", "admin-1")
    assert agent.wallet.agent_id == agent.agent_id
    assert agent.wallet.account_id is None
    assert _audit_actions(session) == ["agent.create"]


def test_wallet_must_have_exactly_one_owner(session):
    session.add(Wallet())  # no account, no agent
    with pytest.raises(IntegrityError):
        session.commit()
