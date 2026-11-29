from dataclasses import asdict, dataclass

@dataclass(frozen=True)
class AgentDefinition:
    id: str
    name: str
    department: str
    floor: str
    purpose: str
    status: str = "planned"

AGENTS = (
    AgentDefinition("alfred", "Alfred", "Diretoria", "10º", "Coordenar agentes, consolidar resultados e prestar contas ao proprietário."),
    AgentDefinition("planning", "Agente de Planejamento", "Planejamento", "9º", "Acompanhar solicitações, pendências e evidências de providência."),
    AgentDefinition("control", "Agente de Controle", "Planejamento", "9º", "Manter estados, prazos, justificativas e trilha de auditoria."),
    AgentDefinition("energy", "Agente de Energia", "Geradores e luminárias", "8º", "Organizar recursos de geradores e luminárias; fornecedor de referência Tecnogera."),
    AgentDefinition("containers", "Agente de Containers", "Containers", "7º", "Organizar solicitações e movimentações de containers; fornecedor de referência Canadá."),
    AgentDefinition("tents", "Agente de Tendas", "Tendas", "6º", "Organizar solicitações e movimentações de tendas; fornecedor de referência Tópicos."),
    AgentDefinition("scaffolding", "Agente de Andaimes", "Andaimes", "5º", "Acompanhar solicitações e controle de andaimes; fornecedor de referência Top Andaimes."),
    AgentDefinition("sanitary", "Agente de Banheiros", "Banheiros", "4º", "Organizar solicitações e movimentações de banheiros; fornecedor de referência Liderban."),
    AgentDefinition("lifting", "Agente de Içamento", "Munck e guindastes", "3º", "Organizar recursos de munck e guindastes; fornecedor de referência Real Guindaste."),
)

def list_agents():
    return [asdict(agent) for agent in AGENTS]
