from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.audit.service import AuditService
from app.database import Base


def test_log_creates_audit_record():
    # Arrange
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    service = AuditService(session)

    # Act
    record = service.log(
        actor_id="System",
        action="wallet.top_up",
        entity="wallet",
        entity_id="42",
        reason="Simulated card top-up",
    )

    # Assert
    assert record.id is not None
    assert record.actor_id == "System"
    assert record.action == "wallet.top_up"
    assert record.entity == "wallet"
    assert record.entity_id == "42"
    assert record.reason == "Simulated card top-up"
    assert record.created_at is not None