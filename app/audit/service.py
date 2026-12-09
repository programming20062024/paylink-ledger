from sqlalchemy.orm import Session

from app.audit.models import AuditLog


class AuditService:
    def __init__(self, session: Session):
        self.session = session

    def log(
        self,
        actor_id: str,
        action: str,
        entity: str,
        entity_id: str,
        reason: str | None = None,
        metadata: dict | None = None,
        commit: bool = True,
    ) -> AuditLog:
        record = AuditLog(
            actor_id=actor_id,
            action=action,
            entity=entity,
            entity_id=entity_id,
            reason=reason,
            extra_data=metadata,
        )
        self.session.add(record)
        if commit:
            self.session.commit()
            self.session.refresh(record)
        else:
            # join the caller's transaction: audit and business change commit together
            self.session.flush()
        return record