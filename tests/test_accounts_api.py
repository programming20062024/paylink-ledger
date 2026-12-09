import uuid

PHONE = "+201000000001"


def _register(client, phone=PHONE):
    return client.post("/api/accounts/register", json={"name": "Youssef", "phone_number": phone})


def test_register_returns_201_with_basic_level_and_wallet(client):
    response = _register(client)
    assert response.status_code == 201
    body = response.json()
    assert body["verification_level"] == "BASIC"
    assert body["status"] == "ACTIVE"
    assert body["wallet_id"]


def test_register_with_missing_details_returns_422_and_creates_nothing(client):
    response = client.post("/api/accounts/register", json={"name": "Youssef"})
    assert response.status_code == 422
    assert "phone_number" in str(response.json())
    assert _register(client).status_code == 201  # the phone is still free


def test_register_with_bad_phone_returns_422(client):
    assert _register(client, "abc").status_code == 422


def test_register_duplicate_phone_returns_409(client):
    _register(client)
    assert _register(client).status_code == 409


def test_get_account_and_404(client):
    created = _register(client).json()
    assert client.get(f"/api/accounts/{created['account_id']}").json() == created
    assert client.get(f"/api/accounts/{uuid.uuid4()}").status_code == 404


def test_verify_flow_and_conflict_on_second_call(client):
    account_id = _register(client).json()["account_id"]
    payload = {"actor_id": "admin-1", "reason": "Simulated ID check"}
    first = client.post(f"/api/accounts/{account_id}/verify", json=payload)
    assert first.status_code == 200
    assert first.json()["verification_level"] == "VERIFIED"
    assert client.post(f"/api/accounts/{account_id}/verify", json=payload).status_code == 409


def test_verify_requires_actor_and_reason(client):
    account_id = _register(client).json()["account_id"]
    response = client.post(f"/api/accounts/{account_id}/verify", json={})
    assert response.status_code == 422


def test_block_and_unblock_endpoints(client):
    account_id = _register(client).json()["account_id"]
    payload = {"actor_id": "support-1", "reason": "Customer reported fraud"}
    blocked = client.post(f"/api/accounts/{account_id}/block", json=payload)
    assert blocked.json()["status"] == "BLOCKED"
    unblocked = client.post(f"/api/accounts/{account_id}/unblock", json=payload)
    assert unblocked.json()["status"] == "ACTIVE"


def test_create_agent_returns_wallet(client):
    response = client.post(
        "/api/agents",
        json={"name": "Shop 1", "contact_number": "+201000000009", "actor_id": "admin-1"},
    )
    assert response.status_code == 201
    assert response.json()["wallet_id"]
