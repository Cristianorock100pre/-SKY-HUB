import json
import secrets
from fastapi import Depends, FastAPI, Header, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session
from .config import settings
from .database import Base, engine, get_db
from .models import AuditEvent, OperationalRequest, CatalogEntry
from .agents import list_agents
from .services.request_workflow import change_request_status
from .schemas import AuditRead, RequestCreate, RequestRead, RequestUpdate, STATUSES, CatalogCreate, CatalogRead

Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="0.1.0")

origins = [origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False, allow_methods=["GET", "POST", "PATCH"], allow_headers=["Authorization", "Content-Type"])

def require_owner(authorization: str | None = Header(default=None)):
    if not settings.owner_api_key:
        raise HTTPException(status_code=503, detail="Autenticação não configurada. Defina SKY_HUB_OWNER_API_KEY.")
    expected = f"Bearer {settings.owner_api_key}"
    if authorization is None or not secrets.compare_digest(authorization, expected):
        raise HTTPException(status_code=401, detail="Acesso não autorizado.")

def audit(db: Session, entity_id: int, action: str, details: dict):
    db.add(AuditEvent(entity_type="request", entity_id=str(entity_id), action=action, actor="owner", details=json.dumps(details, ensure_ascii=False)))

@app.get("/health")
def health():
    return {"status": "ok", "service": "sky-hub-api", "environment": settings.environment}

@app.get("/api/agents", dependencies=[Depends(require_owner)])
def get_agents():
    return list_agents()

@app.get("/api/requests", response_model=list[RequestRead], dependencies=[Depends(require_owner)])
def list_requests(db: Session = Depends(get_db), limit: int = Query(default=100, ge=1, le=500)):
    return list(db.scalars(select(OperationalRequest).order_by(OperationalRequest.created_at.desc()).limit(limit)))

@app.post("/api/requests", response_model=RequestRead, status_code=201, dependencies=[Depends(require_owner)])
def create_request(payload: RequestCreate, db: Session = Depends(get_db)):
    item = OperationalRequest(**payload.model_dump())
    db.add(item)
    db.flush()
    audit(db, item.id, "created", payload.model_dump())
    db.commit()
    db.refresh(item)
    return item

@app.patch("/api/requests/{request_id}", response_model=RequestRead, dependencies=[Depends(require_owner)])
def update_request(request_id: int, payload: RequestUpdate, db: Session = Depends(get_db)):
    item = db.get(OperationalRequest, request_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Solicitação não encontrada.")
    change_request_status(db, item, payload.status, payload.reason)
    db.commit()
    db.refresh(item)
    return item

@app.get("/api/audit", response_model=list[AuditRead], dependencies=[Depends(require_owner)])
def list_audit(db: Session = Depends(get_db), limit: int = Query(default=100, ge=1, le=500)):
    return list(db.scalars(select(AuditEvent).order_by(AuditEvent.created_at.desc()).limit(limit)))


@app.get("/api/catalog", response_model=list[CatalogRead], dependencies=[Depends(require_owner)])
def list_catalog(
    kind: str | None = Query(default=None),
    include_inactive: bool = Query(default=False),
    db: Session = Depends(get_db),
):
    statement = select(CatalogEntry).order_by(CatalogEntry.kind, CatalogEntry.name)
    if kind:
        allowed = {"department", "supplier", "resource", "activity", "responsible", "site"}
        if kind not in allowed:
            raise HTTPException(status_code=422, detail="Tipo de cadastro inválido.")
        statement = statement.where(CatalogEntry.kind == kind)
    if not include_inactive:
        statement = statement.where(CatalogEntry.active.is_(True))
    return list(db.scalars(statement))


@app.post("/api/catalog", response_model=CatalogRead, status_code=201, dependencies=[Depends(require_owner)])
def create_catalog_entry(payload: CatalogCreate, db: Session = Depends(get_db)):
    item = CatalogEntry(**payload.model_dump())
    db.add(item)
    db.flush()
    db.add(AuditEvent(
        entity_type="catalog",
        entity_id=str(item.id),
        action="created",
        actor="owner",
        details=json.dumps(payload.model_dump(), ensure_ascii=False),
    ))
    db.commit()
    db.refresh(item)
    return item


@app.patch("/api/catalog/{entry_id}/active", response_model=CatalogRead, dependencies=[Depends(require_owner)])
def set_catalog_entry_active(entry_id: int, active: bool, db: Session = Depends(get_db)):
    item = db.get(CatalogEntry, entry_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Cadastro não encontrado.")
    previous = item.active
    item.active = active
    db.add(AuditEvent(
        entity_type="catalog",
        entity_id=str(item.id),
        action="active_changed",
        actor="owner",
        details=json.dumps({"from": previous, "to": active}, ensure_ascii=False),
    ))
    db.commit()
    db.refresh(item)
    return item
