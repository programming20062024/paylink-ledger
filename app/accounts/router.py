import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.accounts import schemas
from app.accounts.models import Account, Agent
from app.accounts.service import (
    AccountNotFoundError,
    AccountService,
    AgentService,
    DuplicatePhoneError,
    InvalidStateError,
)
from app.deps import get_db

router = APIRouter(prefix="/api", tags=["accounts"])


def _account_response(account: Account) -> schemas.AccountResponse:
    return schemas.AccountResponse(
        account_id=account.account_id,
        customer_id=account.customer_id,
        wallet_id=account.wallet.wallet_id,
        name=account.customer.name,
        phone_number=account.customer.phone_number,
        verification_level=account.verification_level,
        status=account.status,
        blocked_until=account.blocked_until,
        created_at=account.created_at,
    )


def _agent_response(agent: Agent) -> schemas.AgentResponse:
    return schemas.AgentResponse(
        agent_id=agent.agent_id,
        wallet_id=agent.wallet.wallet_id,
        name=agent.name,
        contact_number=agent.contact_number,
        created_at=agent.created_at,
    )


def _run(action):
    """Translate domain errors into HTTP errors."""
    try:
        return action()
    except AccountNotFoundError:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Account not found") from None
    except DuplicatePhoneError:
        raise HTTPException(status.HTTP_409_CONFLICT, "Phone number already registered") from None
    except InvalidStateError as exc:
        raise HTTPException(status.HTTP_409_CONFLICT, str(exc)) from None


@router.post(
    "/accounts/register",
    response_model=schemas.AccountResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(body: schemas.RegisterRequest, db: Session = Depends(get_db)):
    account = _run(lambda: AccountService(db).register(body.name, body.phone_number))
    return _account_response(account)


@router.get("/accounts/{account_id}", response_model=schemas.AccountResponse)
def get_account(account_id: uuid.UUID, db: Session = Depends(get_db)):
    return _account_response(_run(lambda: AccountService(db).get(account_id)))


@router.post("/accounts/{account_id}/verify", response_model=schemas.AccountResponse)
def verify(account_id: uuid.UUID, body: schemas.AdminActionRequest, db: Session = Depends(get_db)):
    account = _run(lambda: AccountService(db).verify(account_id, body.actor_id, body.reason))
    return _account_response(account)


@router.post("/accounts/{account_id}/block", response_model=schemas.AccountResponse)
def block(account_id: uuid.UUID, body: schemas.BlockRequest, db: Session = Depends(get_db)):
    account = _run(
        lambda: AccountService(db).block(
            account_id, body.actor_id, body.reason, body.blocked_until
        )
    )
    return _account_response(account)


@router.post("/accounts/{account_id}/unblock", response_model=schemas.AccountResponse)
def unblock(account_id: uuid.UUID, body: schemas.AdminActionRequest, db: Session = Depends(get_db)):
    account = _run(lambda: AccountService(db).unblock(account_id, body.actor_id, body.reason))
    return _account_response(account)


@router.post(
    "/agents", response_model=schemas.AgentResponse, status_code=status.HTTP_201_CREATED
)
def create_agent(body: schemas.AgentCreateRequest, db: Session = Depends(get_db)):
    agent = AgentService(db).create(body.name, body.contact_number, body.actor_id)
    return _agent_response(agent)
