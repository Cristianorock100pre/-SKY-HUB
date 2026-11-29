# SKY HUB

Plataforma empresarial de agentes inteligentes e automação.

## Visão geral
A SKY HUB é uma plataforma modular para organizar departamentos, recursos, solicitações, agenda e agentes digitais sob a direção-geral de Alfred e a autoridade do proprietário.

## Primeira entrega
- Painel do proprietário
- Diretoria Alfred e estrutura departamental
- Cadastro configurável de fornecedores e recursos
- Controle de solicitações: solicitada, em uso, mobilização, desmobilização, manutenção, concluída, cancelada e recusada
- Agenda e fechamento diário
- Ambiente visual demonstrativo dos agentes, distinguindo simulação de atividade operacional real
- Histórico local de demonstração

## Segurança e limites
- Nenhum envio de e-mail ou WhatsApp está habilitado.
- Integrações externas devem ser autorizadas e configuradas antes do uso.
- Dados demonstrativos são identificados como demonstração; não representam operações reais.
- Não armazenar segredos ou tokens no repositório.

## Desenvolvimento
Requer Node.js 20+.

```bash
npm install
npm run dev
```

## Estado
Projeto inicializado. Integrações persistentes, autenticação de produção e testes de ponta a ponta ainda precisam ser concluídos antes de uso operacional.


## API (base inicial)
A API fica em `backend/` e oferece:
- `GET /health`: verificação pública de disponibilidade.
- `GET /api/agents`: consulta do registro de agentes planejados (autenticada).\n- `GET /api/requests`: consulta de solicitações (autenticada).
- `POST /api/requests`: cadastro de solicitação (autenticado).
- `PATCH /api/requests/{id}`: atualização de status com justificativa opcional (autenticada).
- `GET /api/audit`: consulta do histórico de auditoria (autenticada).\n- `GET /api/catalog`: consulta cadastros ativos; aceita filtro `kind` e `include_inactive` (autenticada).\n- `POST /api/catalog`: cria departamento, fornecedor, recurso, atividade ou responsável (autenticada).\n- `PATCH /api/catalog/{id}/active?active=true|false`: ativa ou desativa um cadastro, mantendo auditoria (autenticada).

### Executar localmente
Requer Python 3.12+.

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
# Defina SKY_HUB_OWNER_API_KEY com uma chave longa e aleatória
uvicorn app.main:app --reload
```

A API recusa operações protegidas enquanto `SKY_HUB_OWNER_API_KEY` não estiver configurada. Para produção, configure PostgreSQL em `DATABASE_URL`, uma chave secreta forte, CORS com o domínio real e HTTPS. O arquivo `.env.example` documenta as variáveis; não publique segredos no GitHub.

**Limite atual:** esta API ainda não está hospedada nem conectada ao painel web. A autenticação por chave é uma proteção inicial de serviço, não substitui o futuro login individual do proprietário, gestão de sessões e recuperação de acesso.
