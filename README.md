# MedControl

Sistema de gerenciamento de medicamentos domestico com suporte a multiplos usuarios, controle de estoque, previsao de reposicao e lembretes via WhatsApp.

## Funcionalidades

- **Usuarios**: cadastro de membros da casa que tomam medicamentos
- **Medicamentos**: catalogo com unidade padrao, local de compra e prazo de entrega
- **Locais**: locais de armazenamento (gaveta, armario) e compra (farmacia)
- **Prescricoes**: vinculo usuario-medicamento com dosagem, horarios e frequencia flexivel
- **Estoque**: controle de quantidade, ajuste manual, registro de compras
- **Previsao de reposicao**: calculo automatico de quando o medicamento vai acabar, considerando prazo de entrega
- **Lembretes WhatsApp**: envio automatico de lembretes de dose via WAHA
- **Alertas de estoque**: notificacao diaria em grupo do WhatsApp quando estoque esta baixo

## Tecnologias

- **Python 3.12+** com [uv](https://docs.astral.sh/uv/) como gerenciador de pacotes
- **FastAPI** com Jinja2 templates e HTMX
- **SQLModel** (SQLAlchemy + Pydantic) com SQLite
- **APScheduler** para tarefas agendadas
- **WAHA** (WhatsApp HTTP API) para notificacoes
- **Docker** com multi-stage build

## Arquitetura

Clean Architecture com 4 camadas:

```
app/
├── domain/           # Entidades, Value Objects, Protocolos de Repositorio, Servicos
├── application/      # DTOs, Use Cases
├── infrastructure/   # Repositorios SQLModel, WAHA Service, Scheduler
└── presentation/     # Routers FastAPI, Templates, CSS, Dependencies
```

## Como executar

### Desenvolvimento local

```bash
# Instalar dependencias
uv sync

# Copiar variaveis de ambiente
cp .env.example .env

# Rodar a aplicacao
uv run uvicorn app.main:app --host 0.0.0.0 --port 3000 --reload
```

Acesse http://localhost:3000

### Docker Compose (com WAHA)

```bash
# Copiar e editar variaveis
cp .env.example .env

# Subir app + WAHA
docker compose up -d
```

- App: http://localhost:3000
- WAHA Swagger: http://localhost:3002

### Testes

```bash
uv run pytest tests/ -v
```

## Variaveis de ambiente

| Variavel | Descricao | Padrao |
|----------|-----------|--------|
| `DATABASE_URL` | URL do banco SQLite | `sqlite:///./medication.db` |
| `APP_PORT` | Porta da aplicacao | `3000` |
| `DEBUG` | Modo debug | `true` |
| `WAHA_API_URL` | URL da API WAHA | `http://localhost:3002` |
| `WAHA_API_KEY` | Chave de API WAHA | — |
| `WAHA_SESSION` | Nome da sessao WAHA | `default` |
| `STOCK_ALERT_GROUP_ID` | ID do grupo WhatsApp para alertas | — |

## Licenca

Este projeto esta sob licenca MIT.
