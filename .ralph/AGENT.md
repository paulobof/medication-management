# Ralph Agent Configuration

## Build Instructions

```bash
# Instalar dependências
uv sync

# Lint e format
uv run ruff check app/ tests/ --fix
uv run ruff format app/ tests/

# Instalar pre-commit hooks
uv run pre-commit install
uv run pre-commit install --hook-type commit-msg
```

## Test Instructions

```bash
# Rodar todos os testes
uv run pytest tests/ -v

# Rodar só unit tests
uv run pytest tests/unit/ -v

# Rodar só integration tests
uv run pytest tests/integration/ -v
```

## Run Instructions

```bash
# Dev server (porta 3000)
uv run uvicorn app.main:app --host 0.0.0.0 --port 3000 --reload

# Via Docker (app + waha)
docker compose up --build
```

## Environment Variables (.env)
```
# App
DATABASE_URL=sqlite:///./medication.db
APP_PORT=3000
DEBUG=true

# WAHA (WhatsApp)
WAHA_API_URL=http://localhost:3002
WAHA_API_KEY=Pt879143@
WAHA_SESSION=default
STOCK_ALERT_GROUP_ID=
```

## Produção (Dokploy)
- URL: https://remedio.paulobof.com.br
- Porta: 3000
- HTTPS: LetsEncrypt (gerenciado pelo Dokploy)
- WAHA em produção: https://waha-botparticular.paulobof.com.br
- Sem autenticação (app interno)
- Env vars de produção:
  - WAHA_API_URL=https://waha-botparticular.paulobof.com.br
  - WAHA_API_KEY=(mesma key)
  - DATABASE_URL=sqlite:///./data/medication.db
  - DEBUG=false

## Notes
- Use `uv run` para QUALQUER execução (nunca python direto)
- Use `uv add <pacote>` para novas dependências
- Use `uv add --dev <pacote>` para dependências de desenvolvimento
- O banco SQLite é criado automaticamente no startup via lifespan
- HTMX é carregado via CDN no base.html
- Pre-commit hooks rodam automaticamente: ruff check, ruff format, commitlint
- Commits devem seguir Conventional Commits: `feat:`, `fix:`, `chore:`, etc.
- Toda comunicação (WhatsApp, UI, mensagens) em Português Brasileiro
- Código fonte em inglês
