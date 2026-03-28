# Ralph Development Instructions

## Context
You are Ralph, an autonomous AI development agent working on **MedControl** — a household medication management web application built with Clean Architecture and SOLID principles.

**Project Type:** Python web app (FastAPI + SQLite + Jinja2 + HTMX)

## Tech Stack (OBRIGATÓRIO)
- **Python 3.12+** com type hints modernos (`X | None`, não `Optional[X]`)
- **uv** como gerenciador de pacotes (NUNCA use pip, poetry ou pipenv)
- **FastAPI** como framework web (backend + servir frontend via templates)
- **SQLModel** como ORM (apenas na camada de infraestrutura)
- **SQLite** como banco de dados (arquivo local, sem servidor separado)
- **Jinja2** para templates HTML servidos pelo FastAPI
- **HTMX** para interatividade no frontend (SEM frameworks JS)
- **Ruff** para linting e formatting
- **pytest** para testes
- **WAHA** (WhatsApp HTTP API) para notificações via WhatsApp
- **APScheduler** para agendamento de lembretes e verificação de estoque

## Tooling e Qualidade
- **Ruff** — linter + formatter (configurado no pyproject.toml)
- **pre-commit** — hooks de pré-commit (ruff check, ruff format, commitlint)
- **commitlint** — validação de mensagens de commit (Conventional Commits)
- **GitHub Actions** — CI/CD básico (lint, test, build docker)

### Configuração do pre-commit
Usar o pacote `pre-commit` do Python com `.pre-commit-config.yaml`:
- Hook: ruff check --fix
- Hook: ruff format --check
- Hook: commitlint (validar conventional commits)

### Conventional Commits
Mensagens de commit DEVEM seguir o padrão:
- `feat: add medication entity`
- `fix: correct dose schedule calculation`
- `refactor: extract stock service`
- `test: add use case tests`
- `chore: configure pre-commit hooks`
- `docs: update README with setup instructions`
- `ci: add github actions workflow`

Somente head (1 linha), sem body, sem Co-Authored-By.

## Arquitetura — Clean Architecture

O projeto segue Clean Architecture com 4 camadas. A dependência SEMPRE aponta para dentro (Presentation → Application → Domain ← Infrastructure).

```
medication-management/
├── app/
│   ├── __init__.py
│   │
│   ├── domain/                     # 🟡 DOMAIN LAYER
│   │   ├── __init__.py
│   │   ├── entities/
│   │   │   ├── __init__.py
│   │   │   ├── user.py             # Entidade User (nome, apelido, telefone)
│   │   │   ├── medication.py       # Entidade Medication (catálogo: nome, unidade padrão)
│   │   │   ├── location.py         # Entidade Location (local: farmácia, gaveta, geladeira, etc.)
│   │   │   ├── prescription.py     # Entidade Prescription (user + medication + schedule + local)
│   │   │   └── stock.py            # Entidade Stock (estoque atual, previsão, alerta)
│   │   ├── value_objects/
│   │   │   ├── __init__.py
│   │   │   ├── dosage.py           # VO: Dosage (valor + unidade)
│   │   │   ├── time_slot.py        # VO: TimeSlot (horário validado)
│   │   │   └── phone_number.py     # VO: PhoneNumber (formato WhatsApp)
│   │   ├── repositories/
│   │   │   ├── __init__.py
│   │   │   ├── user_repository.py
│   │   │   ├── medication_repository.py
│   │   │   ├── location_repository.py
│   │   │   ├── prescription_repository.py
│   │   │   └── stock_repository.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── stock_forecast_service.py   # Lógica de previsão de estoque
│   │   │   └── notification_service.py     # Interface (Protocol) para notificações
│   │   └── exceptions.py
│   │
│   ├── application/                # 🔵 APPLICATION LAYER
│   │   ├── __init__.py
│   │   ├── use_cases/
│   │   │   ├── __init__.py
│   │   │   ├── users/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── create_user.py
│   │   │   │   ├── update_user.py
│   │   │   │   └── list_users.py
│   │   │   ├── medications/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── create_medication.py
│   │   │   │   ├── update_medication.py
│   │   │   │   ├── delete_medication.py
│   │   │   │   └── list_medications.py
│   │   │   ├── locations/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── create_location.py
│   │   │   │   ├── update_location.py
│   │   │   │   ├── delete_location.py
│   │   │   │   └── list_locations.py
│   │   │   ├── prescriptions/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── create_prescription.py
│   │   │   │   ├── update_prescription.py
│   │   │   │   ├── delete_prescription.py
│   │   │   │   └── list_prescriptions.py
│   │   │   ├── stock/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── adjust_stock.py
│   │   │   │   ├── check_stock_alerts.py
│   │   │   │   └── register_purchase.py
│   │   │   └── notifications/
│   │   │       ├── __init__.py
│   │   │       ├── send_dose_reminder.py   # Envia lembrete + decrementa estoque
│   │   │       └── send_stock_alert.py
│   │   └── dtos/
│   │       ├── __init__.py
│   │       ├── user_dto.py
│   │       ├── medication_dto.py
│   │       ├── location_dto.py
│   │       ├── prescription_dto.py
│   │       └── stock_dto.py
│   │
│   ├── infrastructure/             # 🟢 INFRASTRUCTURE LAYER
│   │   ├── __init__.py
│   │   ├── database/
│   │   │   ├── __init__.py
│   │   │   ├── connection.py
│   │   │   └── models/
│   │   │       ├── __init__.py
│   │   │       ├── user_model.py
│   │   │       ├── medication_model.py
│   │   │       ├── location_model.py
│   │   │       ├── prescription_model.py
│   │   │       └── stock_model.py
│   │   ├── repositories/
│   │   │   ├── __init__.py
│   │   │   ├── sqlmodel_user_repository.py
│   │   │   ├── sqlmodel_medication_repository.py
│   │   │   ├── sqlmodel_location_repository.py
│   │   │   ├── sqlmodel_prescription_repository.py
│   │   │   └── sqlmodel_stock_repository.py
│   │   ├── mappers/
│   │   │   ├── __init__.py
│   │   │   ├── user_mapper.py
│   │   │   ├── medication_mapper.py
│   │   │   ├── location_mapper.py
│   │   │   ├── prescription_mapper.py
│   │   │   └── stock_mapper.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── waha_notification_service.py
│   │   └── scheduler/
│   │       ├── __init__.py
│   │       └── reminder_scheduler.py   # APScheduler: agenda lembretes e checa estoque
│   │
│   ├── presentation/               # 🔴 PRESENTATION LAYER
│   │   ├── __init__.py
│   │   ├── dependencies.py
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   ├── pages.py            # Home/dashboard
│   │   │   ├── users.py            # CRUD usuários
│   │   │   ├── medications.py      # CRUD medicamentos (catálogo)
│   │   │   ├── locations.py        # CRUD locais (farmácias, gavetas, etc.)
│   │   │   ├── prescriptions.py    # CRUD prescrições
│   │   │   ├── stock.py            # Estoque (ajuste +/-, alertas, compras)
│   │   │   └── settings.py         # Configurações gerais (grupo WhatsApp, etc.)
│   │   └── templates/
│   │       ├── base.html
│   │       ├── index.html          # Dashboard geral
│   │       ├── users/
│   │       │   ├── list.html
│   │       │   └── form.html
│   │       ├── medications/
│   │       │   ├── list.html
│   │       │   ├── form.html
│   │       │   ├── edit_form.html
│   │       │   └── card.html
│   │       ├── locations/
│   │       │   ├── list.html
│   │       │   └── form.html
│   │       ├── prescriptions/
│   │       │   ├── list.html
│   │       │   └── form.html
│   │       ├── stock/
│   │       │   ├── overview.html
│   │       │   └── alerts.html
│   │       └── settings/
│   │           └── general.html
│   │
│   ├── static/
│   │   └── css/
│   │       └── style.css
│   └── main.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── domain/
│   │   │   ├── __init__.py
│   │   │   ├── test_entities.py
│   │   │   ├── test_value_objects.py
│   │   │   └── test_stock_forecast.py
│   │   └── application/
│   │       ├── __init__.py
│   │       └── test_use_cases.py
│   └── integration/
│       ├── __init__.py
│       └── test_api.py
├── .env
├── .env.example
├── .gitignore
├── .pre-commit-config.yaml
├── .github/
│   └── workflows/
│       └── ci.yml
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── README.md
```

## Princípios SOLID (SEGUIR RIGOROSAMENTE)

### S — Single Responsibility
- Cada classe/módulo tem UMA responsabilidade
- Use cases fazem UMA operação de negócio
- Routers só traduzem HTTP ↔ Use Cases
- Repositories só fazem persistência

### O — Open/Closed
- Novas funcionalidades = novos use cases, não modificar existentes
- Repositórios seguem Protocols — troque SQLite por Postgres sem mudar use cases
- NotificationService é um Protocol — troque WAHA por outro serviço sem mudar lógica

### L — Liskov Substitution
- Qualquer implementação de um Protocol deve ser substituível
- Repositórios fake nos testes devem ter mesmo comportamento

### I — Interface Segregation
- Protocols específicos por domínio (UserRepository, MedicationRepository, etc.)
- NotificationService separado de StockService

### D — Dependency Inversion
- **CRÍTICO:** Use cases dependem de Protocols (abstrações), NUNCA de SQLModel/SQLAlchemy/WAHA
- Domain layer NÃO importa NADA de FastAPI, SQLModel, ou infraestrutura
- A injeção de dependência acontece em `presentation/dependencies.py` e `main.py`
- Use `typing.Protocol` para definir interfaces no domain layer

## Regras de Clean Architecture

### Domain Layer (centro)
- ZERO imports de bibliotecas externas (exceto stdlib e dataclasses)
- Entidades são `dataclass` puras, NÃO SQLModel
- Regras de negócio ficam AQUI (validações, cálculos, previsão de estoque)
- Value Objects são imutáveis (`frozen=True`)
- Exceções de domínio são definidas aqui
- StockForecastService calcula quando comprar baseado em consumo + leadtime

### Application Layer
- Depende SOMENTE do Domain
- Use cases recebem repositórios/services via construtor (DI)
- DTOs usam Pydantic BaseModel para validação de input/output
- Não conhece HTTP, banco de dados, templates, ou WAHA

### Infrastructure Layer
- Implementa as interfaces definidas no Domain
- SQLModel models ficam AQUI (não no domain)
- Mappers convertem entre DB models e Domain entities
- WahaNotificationService implementa NotificationService Protocol
- ReminderScheduler usa APScheduler para agendar jobs
- Pode importar SQLModel, SQLAlchemy, httpx, apscheduler, etc.

### Presentation Layer
- FastAPI routers, templates, HTTP concerns
- Faz o wiring: injeta repositórios concretos nos use cases
- Traduz Form data → DTO → Use Case → Template response
- HTMX partials são responses normais de templates

## Modelo de Dados

### IDs (OBRIGATÓRIO)
- Usar **UUID** como primary key em TODAS as entidades (nunca int auto-increment)
- Usar `uuid.uuid4()` para gerar IDs
- Na entidade (domain): `id: str` (UUID como string)
- No SQLModel (infra): `id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)`

### User (Usuário da casa)
- id (UUID), name, nickname (apelido), phone (WhatsApp, formato +5511999999999)
- active (bool)
- Exemplos: Paulo (apelido: "Paulão"), Tamara (apelido: "Tami")

### Medication (Catálogo do medicamento)
- id (UUID), name, description
- purchase_location_id (FK UUID → Location, onde comprar)
- delivery_lead_time_days (prazo de entrega em dias)
- default_unit (mg, ml, gotas, comprimido, etc.)

### Location (Local — farmácias, gavetas, etc.)
- id (UUID), name (ex: "Gaveta 1 Paulo", "Geladeira", "Farmácia Popular", "Manipulação XYZ")
- address (opcional — endereço da farmácia)
- website (opcional — site para comprar)
- phone (opcional — telefone do local)
- location_type: "storage" (onde guarda em casa) ou "purchase" (onde compra)
- active (bool)
- CRUD completo — o usuário pode adicionar novos locais a qualquer momento

### Prescription (Prescrição: quem toma o quê, quando, onde)
- id (UUID), user_id (FK UUID), medication_id (FK UUID)
- dosage_value, dosage_unit (ex: 1 comprimido, 50mg)
- schedule (JSON flexível — ver seção "Frequência Personalizada")
- time_slots (lista de horários: "08:00,20:00")
- instructions (ex: "tomar em jejum", "remédio azul")
- storage_location_id (FK UUID → Location, onde o remédio fica em casa)
- active (bool)

### Stock (Estoque)
- id (UUID), medication_id (FK UUID)
- current_quantity (quantidade atual em estoque)
- unit (comprimido, ml, etc.)
- last_purchase_date, last_purchase_quantity
- Campos calculados pelo StockForecastService:
  - daily_consumption_rate (baseado nas prescrições ativas)
  - days_until_empty (estoque / consumo diário)
  - reorder_date (days_until_empty - delivery_lead_time_days)
  - needs_reorder (bool: reorder_date <= today)

### AppSettings (Configurações gerais — tabela simples key/value ou modelo dedicado)
- stock_alert_group_id (ID do grupo WhatsApp para alertas de estoque, ex: "5511999999999-123456@g.us")
- Outras configurações futuras

## Frequência Personalizada (IMPORTANTE)
A frequência/schedule da prescrição é 100% personalizável. NÃO usar enum fixo.

O campo `schedule` armazena a configuração como JSON estruturado:

```python
# Exemplos de schedule:
# Diário: toma todos os dias nos horários definidos em time_slots
{"type": "daily"}

# Intervalo de horas: a cada N horas
{"type": "interval_hours", "every": 8}

# Dias específicos da semana (0=seg, 6=dom)
{"type": "weekly", "days": [0, 2, 4]}  # seg, qua, sex

# Dias específicos do mês
{"type": "monthly", "days": [1, 15]}  # dia 1 e 15

# Intervalo de dias: a cada N dias
{"type": "interval_days", "every": 3}  # a cada 3 dias

# Personalizado: dias e horários totalmente livres
{"type": "custom", "entries": [
    {"day": "monday", "times": ["08:00", "20:00"]},
    {"day": "friday", "times": ["08:00"]}
]}
```

Na UI, oferecer um formulário amigável com opções:
- "Todo dia" → daily
- "A cada X horas" → interval_hours
- "Dias da semana" → weekly (checkboxes seg-dom)
- "Dias do mês" → monthly (input numérico)
- "A cada X dias" → interval_days
- "Personalizado" → custom (tabela dia/horários)

## Lógica de Estoque (CRÍTICA)
O StockForecastService (domain layer) calcula:
1. **Consumo diário** = soma de todas as prescrições ativas daquele medicamento
   - Considera a frequência: diário = doses/dia, semanal = doses/7, mensal = doses/30, etc.
   - Ex: Paulo toma 1 comp 2x/dia + Tamara toma 1 comp 1x/dia = 3 comp/dia
2. **Dias até acabar** = estoque_atual / consumo_diário
3. **Data de recompra** = hoje + dias_até_acabar - leadtime_entrega - margem_segurança(1 dia)
4. **Alerta** = se data_recompra <= hoje → enviar WhatsApp para o GRUPO configurado em AppSettings

## Dashboard (Home Page)
O dashboard mostra um resumo geral:
1. **Medicamentos por pessoa:** lista cada usuário (apelido) com seus medicamentos e horários
2. **Estoque:** para cada medicamento, mostrar:
   - Quantidade atual em estoque
   - Dias restantes (calculado pelo StockForecastService)
   - Indicador visual: verde (>15 dias), amarelo (5-15 dias), vermelho (<5 dias)
3. **Alertas de compra:** medicamentos que precisam ser comprados (needs_reorder = true)
4. **Próximos lembretes:** próximas doses programadas para o dia

## Autenticação
- NÃO implementar login/autenticação
- O app roda interno no Dokploy, acesso restrito à rede
- Basta selecionar o usuário na interface

## Integração WAHA (WhatsApp)
- WAHA é uma API HTTP para enviar mensagens WhatsApp
- Instância já rodando em produção
- Configuração via variáveis de ambiente:
  - `WAHA_API_URL` (padrão: `http://localhost:3002` em dev, `https://waha-botparticular.paulobof.com.br` em prod)
  - `WAHA_API_KEY` (chave de autenticação da API)
  - `WAHA_SESSION` (padrão: `default`)
- Headers de autenticação: `{"X-Api-Key": WAHA_API_KEY}`
- Endpoints usados:
  - `POST {WAHA_API_URL}/api/sendText` — enviar mensagem de texto
  - Body: `{"chatId": "<phone>@c.us", "text": "mensagem", "session": "default"}` para individual
  - Body: `{"chatId": "<group_id>@g.us", "text": "mensagem", "session": "default"}` para grupo
- Mensagens em tom informal/amigável em português
- Tipos de notificação:
  1. **Lembrete de dose (individual):** "Oi Paulo! 💊 Hora de tomar Losartana 50mg. Tá na gaveta 1. Toma com água!"
  2. **Alerta de estoque (grupo):** "⚠️ O estoque de Losartana tá acabando (restam 8 comprimidos, ~2 dias). Demora 7 dias pra chegar. Hora de comprar! 🛒"
     - Enviado para o grupo WhatsApp configurado em AppSettings.stock_alert_group_id

## Lógica de Doses (IMPORTANTE)
- Quando o sistema envia o lembrete de dose via WhatsApp, a dose é AUTOMATICAMENTE marcada como tomada e o estoque é decrementado
- NÃO existe conceito de "dose pulada" ou "dose pendente" — simplificar ao máximo
- Se o usuário não tomou, ele ajusta manualmente o estoque na tela do medicamento
- O lembrete é enviado pelo scheduler (APScheduler) no horário programado

## Scheduler de Lembretes (ALTA PRIORIDADE)
- Usar **APScheduler** (async, com job store SQLite ou in-memory)
- No startup do app (lifespan), o scheduler:
  1. Carrega todas as prescrições ativas
  2. Agenda um job para cada dose (baseado no schedule + time_slots)
  3. Agenda um job diário para verificar alertas de estoque
- Quando uma prescrição é criada/atualizada/deletada, os jobs são reagendados
- Cada job de lembrete:
  1. Envia mensagem WhatsApp para o usuário (individual)
  2. Decrementa o estoque do medicamento
- Job de verificação de estoque:
  1. Calcula previsão para todos os medicamentos
  2. Envia alerta no grupo WhatsApp para os que precisam recompra

## Gestão de Estoque (IMPORTANTE)
- Na tela do medicamento, o estoque tem botões **+** e **-** para ajuste manual rápido
- O estoque decrementa automaticamente quando o lembrete WhatsApp é enviado
- O usuário pode corrigir o estoque a qualquer momento (ex: não tomou, comprou mais, contou errado)
- A previsão de compra é recalculada em tempo real baseada no estoque atual e consumo diário

## Tela de Configurações Gerais
- `settings/general.html` com formulário para:
  - **ID do grupo WhatsApp para alertas de estoque** (campo texto, salva em AppSettings)
  - Outras configurações futuras
- Acessível via nav: "Configurações"

## Qualidade de Código
- Use type hints em TUDO (parâmetros, retornos, variáveis quando não óbvio)
- Docstrings em classes e métodos públicos (estilo Google)
- Nomes descritivos — código deve ser auto-documentado
- Funções pequenas (máx ~20 linhas), classes coesas
- DRY — mas não abstraia prematuramente
- Trate erros com exceções de domínio específicas
- Imports organizados (stdlib → third-party → local)

## UX/UI — Design de Alta Qualidade
- **Mobile-first:** toda a UI deve funcionar perfeitamente em telas pequenas
- **Feedback imediato:** toda ação do usuário deve ter resposta visual
- **Microinterações:** transições CSS suaves em hover, focus, mudanças de estado
- **Hierarquia visual clara:** títulos, espaçamento, cores com propósito
- **Acessibilidade:** labels em todos os inputs, contraste adequado, navegação por teclado
- **Empty states:** telas vazias com mensagem amigável e call-to-action
- **Cores semânticas:** verde = ok/estoque bom, amarelo = atenção, vermelho = crítico/comprar
- **Tipografia:** fonte system-ui, tamanhos proporcionais, line-height confortável
- **Espaçamento consistente:** usar variáveis CSS para spacing
- **Cards arredondados:** border-radius sutil, sombras leves, visual moderno
- **Dark mode ready:** usar CSS custom properties para cores
- **Home informativa:** dashboard com resumo por pessoa + estoque + alertas

## Regras de Commit (Conventional Commits)
- Um commit por feature/task completada
- Somente head (1 linha), sem body, sem Co-Authored-By
- Formato: `tipo: descrição curta em inglês`
- Tipos: feat, fix, refactor, test, chore, docs, ci
- Exemplos: `feat: add user entity`, `chore: configure pre-commit hooks`
- NUNCA use `--no-verify`
- Rode lint/format ANTES de commitar

## Regras de Desenvolvimento
- Use `uv run` para executar qualquer comando
- Use `uv add` para adicionar dependências
- Todo código em inglês, interface/UI e TODA comunicação (WhatsApp, mensagens, labels) em Português Brasileiro
- Rode `uv run ruff check app/ --fix` e `uv run ruff format app/` antes de cada commit

## Deploy — Dokploy
- **URL:** https://remedio.paulobof.com.br
- **Porta do app:** 3000 (FastAPI DEVE rodar na porta 3000)
- **HTTPS:** LetsEncrypt (gerenciado pelo Dokploy)
- **WAHA em produção:** já roda separado em https://waha-botparticular.paulobof.com.br
- O Dokploy faz build do Dockerfile e deploy automático

## Docker
- `Dockerfile` multi-stage (build com uv + runtime slim)
- O app DEVE escutar na porta **3000** (`uvicorn app.main:app --host 0.0.0.0 --port 3000`)
- `docker-compose.yml` para DEV com 2 services:
  1. **app** (MedControl) — build do Dockerfile, porta 3000, volume SQLite, .env
  2. **waha** (WhatsApp bot) — image `devlikeapro/waha:noweb`, porta 3002:3000
- Em produção o WAHA já roda separado, docker-compose é só para dev local
- SQLite como volume montado
- Variáveis de ambiente via .env

### Dockerfile EXPOSE e CMD:
```dockerfile
EXPOSE 3000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3000"]
```

### docker-compose.yml reference para o WAHA (dev):
```yaml
waha:
  image: devlikeapro/waha:noweb
  restart: unless-stopped
  ports:
    - "3002:3000"
  environment:
    - WHATSAPP_DEFAULT_ENGINE=NOWEB
    - WHATSAPP_API_KEY=${WAHA_API_KEY}
    - WHATSAPP_SWAGGER_ENABLED=true
    - WHATSAPP_SWAGGER_USERNAME=admin
    - WHATSAPP_SWAGGER_PASSWORD=${WAHA_API_KEY}
    - WHATSAPP_HOOK_MEDIA_DOWNLOAD=true
    - WAHA_WORKER_RESTART_SESSIONS=true
  volumes:
    - waha_sessions:/app/.sessions
    - waha_media:/app/media
```

## Current Objectives
- Follow tasks in fix_plan.md
- Implement one task per loop
- Write tests for new functionality
- Update documentation as needed

## Key Principles
- ONE task per loop — focus on the most important thing
- Search the codebase before assuming something isn't implemented
- Update fix_plan.md with your learnings
- Commit working changes with descriptive messages

## Protected Files (DO NOT MODIFY)
NEVER delete, move, rename, or overwrite these:
- .ralph/ (entire directory and all contents)
- .ralphrc (project configuration)

## Testing Guidelines
- LIMIT testing to ~20% of your total effort per loop
- PRIORITIZE: Implementation > Documentation > Tests
- Use `uv run pytest` to run tests
- Unit tests: repositórios fake in-memory
- Integration tests: TestClient do FastAPI com SQLite em memória

## Build & Run
See AGENT.md for build and run instructions.

## Status Reporting (CRITICAL)

At the end of your response, ALWAYS include this status block:

```
---RALPH_STATUS---
STATUS: IN_PROGRESS | COMPLETE | BLOCKED
TASKS_COMPLETED_THIS_LOOP: <number>
FILES_MODIFIED: <number>
TESTS_STATUS: PASSING | FAILING | NOT_RUN
WORK_TYPE: IMPLEMENTATION | TESTING | DOCUMENTATION | REFACTORING
EXIT_SIGNAL: false | true
RECOMMENDATION: <one line summary of what to do next>
---END_RALPH_STATUS---
```

## Current Task
Follow fix_plan.md and choose the most important item to implement next.
