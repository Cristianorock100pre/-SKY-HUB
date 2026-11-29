from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

STATUSES = {"Solicitada", "Em uso", "Mobilização solicitada", "Em mobilização", "Desmobilização solicitada", "Em desmobilização", "Manutenção", "Concluída", "Cancelada", "Recusada"}

class RequestCreate(BaseModel):
    resource: str = Field(min_length=2, max_length=160)
    site: str = Field(min_length=2, max_length=200)
    supplier: str = Field(min_length=2, max_length=160)
    owner: str = Field(default="Proprietário", max_length=120)

class RequestUpdate(BaseModel):
    status: str
    reason: str | None = Field(default=None, max_length=2000)

class RequestRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    resource: str
    site: str
    supplier: str
    status: str
    owner: str
    created_at: datetime
    updated_at: datetime

class AuditRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    entity_type: str
    entity_id: str
    action: str
    actor: str
    details: str
    created_at: datetime


from typing import Literal

CatalogKind = Literal["department", "supplier", "resource", "activity", "responsible", "site"]

class CatalogCreate(BaseModel):
    kind: CatalogKind
    name: str = Field(min_length=2, max_length=160)
    department: str = Field(default="", max_length=160)
    notes: str = Field(default="", max_length=2000)

class CatalogRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    kind: str
    name: str
    department: str
    notes: str
    active: bool
    created_at: datetime
