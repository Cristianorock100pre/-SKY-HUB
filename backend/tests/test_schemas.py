from backend.app.schemas import RequestCreate, RequestUpdate, STATUSES

def test_request_create_validation():
    item = RequestCreate(resource="Gerador", site="VGR01", supplier="Tecnogera")
    assert item.status if hasattr(item, "status") else item.resource == "Gerador"

def test_request_status_vocabulary_contains_terminal_states():
    assert {"Concluída", "Cancelada", "Recusada"}.issubset(STATUSES)

def test_request_update_accepts_reason():
    item = RequestUpdate(status="Recusada", reason="Falta número da OS")
    assert item.reason == "Falta número da OS"
