from collections.abc import Iterator

from sqlalchemy.orm import Session

from app.database import SessionLocal


def get_db() -> Iterator[Session]:
    """Open one database session per request and always close it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
