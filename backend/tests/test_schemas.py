from app.schemas import RequestCreate, RequestUpdate, STATUSES

def test_request_create_validation():
    item = RequestCreate(resource="Gerador", site="VGR01", supplier="Tecnogera")
    assert item.resource == "Gerador"

def test_request_status_vocabulary_contains_terminal_states():
    assert {"Concluída", "Cancelada", "Recusada"}.issubset(STATUSES)

def test_request_update_accepts_reason():
    item = RequestUpdate(status="Recusada", reason="Falta número da OS")
    assert item.reason == "Falta número da OS"


def test_catalog_accepts_supported_kinds():
    from app.schemas import CatalogCreate
    for kind in ("department", "supplier", "resource", "activity", "responsible", "site"):
        item = CatalogCreate(kind=kind, name="Cadastro de teste")
        assert item.kind == kind


def test_catalog_rejects_unknown_kind():
    import pytest
    from pydantic import ValidationError
    from app.schemas import CatalogCreate
    with pytest.raises(ValidationError):
        CatalogCreate(kind="unknown", name="Cadastro inválido")
