from fastapi import HTTPException
from sqlalchemy.orm import Session
from ..models import OperationalRequest, AuditEvent
from ..schemas import STATUSES

def change_request_status(db: Session, item: OperationalRequest, status: str, reason: str | None, actor: str = "owner"):
    if status not in STATUSES:
        raise HTTPException(status_code=422, detail="Status inválido.")
    if status in {"Cancelada", "Recusada"} and not (reason and reason.strip()):
        raise HTTPException(status_code=422, detail="Informe a justificativa para cancelamento ou recusa.")
    previous = item.status
    item.status = status
    import json
    db.add(AuditEvent(
        entity_type="request",
        entity_id=str(item.id),
        action="status_changed",
        actor=actor,
        details=json.dumps({"from": previous, "to": status, "reason": reason}, ensure_ascii=False),
    ))
    return item
