# SKY HUB — arquitetura inicial

## Domínios
- Identidade e acesso: autenticação, sessões, papéis e autorização do proprietário.
- Diretoria: Alfred, coordenação de agentes, fila de tarefas e aprovações.
- Operações: recursos, fornecedores, solicitações, mobilização, uso, desmobilização e manutenção.
- Planejamento: prazos, pendências, confirmação humana e fechamento diário.
- Agenda: compromissos, rotina da manhã e fechamento do dia.
- Auditoria: eventos imutáveis, correções como novos eventos e políticas de retenção.
- Ambiente visual: visualização de agentes e eventos reais; nenhuma animação deve fingir execução.
- Integrações: conectores somente leitura para e-mail e WhatsApp, mediante autorização explícita.

## Fornecedores iniciais
| Recurso | Fornecedor |
|---|---|
| Geradores e luminárias | Tecnogera |
| Containers | Canadá |
| Tendas | Tópicos |
| Andaimes | Top Andaimes |
| Banheiros | Liderban |
| Caminhão munck e guindastes | Real Guindaste |

Topografia não faz parte do escopo inicial; a arquitetura deve permitir adicioná-la posteriormente.

## Ciclo de solicitação
Solicitada → em análise → aguardando confirmação → mobilização → em uso → desmobilização → concluída.
Estados alternativos: cancelada e recusada. Recusa por falta de informação exige registro da justificativa e ação de complementação no sistema de origem.

A ausência de registro não prova que uma tarefa não foi realizada. O sistema deve perguntar ao proprietário antes de concluir isso.

## Segurança
- Nunca implementar envio de e-mail ou WhatsApp neste escopo.
- Credenciais somente em secret manager/variáveis protegidas, nunca no Git.
- Autenticação e autorização antes de expor dados reais.
- Logs operacionais com trilha de auditoria.
- Conversas recreativas podem ter retenção curta; decisões e fatos operacionais devem ser preservados conforme política aprovada pelo proprietário.

## Estado técnico
A interface atual é uma primeira entrega demonstrativa em React + TypeScript + Vite. Ainda não existe API, banco persistente, autenticação de produção, execução real de agentes ou conectores. O ambiente visual dos agentes está identificado como conceitual para evitar confusão com atividade real.
