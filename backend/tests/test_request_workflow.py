from types import SimpleNamespace
import pytest
from fastapi import HTTPException
from app.services.request_workflow import change_request_status

class FakeDB:
    def __init__(self):
        self.events = []
    def add(self, event):
        self.events.append(event)

def test_cancel_requires_reason():
    db = FakeDB()
    item = SimpleNamespace(id=12, status="Solicitada")
    with pytest.raises(HTTPException) as exc:
        change_request_status(db, item, "Cancelada", None)
    assert exc.value.status_code == 422
    assert item.status == "Solicitada"
    assert db.events == []

def test_refusal_requires_reason():
    db = FakeDB()
    item = SimpleNamespace(id=13, status="Solicitada")
    with pytest.raises(HTTPException):
        change_request_status(db, item, "Recusada", " ")
    assert item.status == "Solicitada"

def test_valid_status_change_creates_audit_event():
    db = FakeDB()
    item = SimpleNamespace(id=14, status="Solicitada")
    change_request_status(db, item, "Recusada", "Falta número da OS")
    assert item.status == "Recusada"
    assert len(db.events) == 1
    assert db.events[0].action == "status_changed"
    assert "Falta número da OS" in db.events[0].details
