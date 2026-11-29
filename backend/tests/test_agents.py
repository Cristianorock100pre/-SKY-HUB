from app.agents import AGENTS, list_agents

def test_agent_registry_has_alfred_and_operational_departments():
    agents = list_agents()
    ids = {agent["id"] for agent in agents}
    assert "alfred" in ids
    assert {"planning", "energy", "containers", "tents", "scaffolding", "sanitary", "lifting"}.issubset(ids)

def test_agents_are_not_claimed_as_running_before_runtime_exists():
    assert all(agent.status == "planned" for agent in AGENTS)

def test_agent_ids_are_unique():
    ids = [agent.id for agent in AGENTS]
    assert len(ids) == len(set(ids))
