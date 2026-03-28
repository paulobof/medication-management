# Ralph Fix Plan — MedControl (Clean Architecture)

## Fase 0: Setup e Tooling (High Priority)
- [ ] Remover arquivos da estrutura antiga em app/ (models.py, database.py, routers/, templates/, templating.py, main.py)
- [ ] Criar .env.example e .env com variáveis (DATABASE_URL, WAHA_API_URL, WAHA_API_KEY, WAHA_SESSION, DEBUG)
- [ ] Criar .gitignore completo (venv, __pycache__, *.db, .env, .ralph/logs, etc.)
- [ ] Configurar Ruff no pyproject.toml (rules, line-length, target-version)
- [ ] Instalar e configurar pre-commit (.pre-commit-config.yaml com ruff hooks)
- [ ] Configurar commitlint para Conventional Commits
- [ ] Criar Dockerfile multi-stage (build com uv + runtime slim, porta 3000)
- [ ] Criar docker-compose.yml (app porta 3000 + waha porta 3002 + volumes SQLite/sessions + .env)
- [ ] Criar .github/workflows/ci.yml (lint, test, build docker)
- [ ] Criar estrutura de pastas da Clean Architecture

## Fase 1: Domain Layer — Entidades e Value Objects (High Priority)
- [ ] Criar VO: Dosage (valor + unidade, frozen, validação)
- [ ] Criar VO: TimeSlot (horário validado HH:MM, frozen)
- [ ] Criar VO: PhoneNumber (formato WhatsApp +55..., validação)
- [ ] Criar entidade User (id UUID, name, nickname, phone, active)
- [ ] Criar entidade Medication (id UUID, name, description, purchase_location_id, lead_time, default_unit)
- [ ] Criar entidade Location (id UUID, name, address, website, phone, location_type, active)
- [ ] Criar entidade Prescription (id UUID, user_id, medication_id, dosage, schedule JSON, time_slots, instructions, storage_location_id)
- [ ] Criar entidade Stock (id UUID, medication_id, current_quantity, unit, last_purchase)
- [ ] Criar exceções de domínio (UserNotFound, MedicationNotFound, LocationNotFound, InvalidDosage, etc.)

## Fase 2: Domain Layer — Services e Repositories (High Priority)
- [ ] Criar Protocol: UserRepository
- [ ] Criar Protocol: MedicationRepository
- [ ] Criar Protocol: LocationRepository
- [ ] Criar Protocol: PrescriptionRepository
- [ ] Criar Protocol: StockRepository
- [ ] Criar Protocol: NotificationService (send_dose_reminder, send_stock_alert)
- [ ] Criar StockForecastService (calcular consumo diário considerando frequências variáveis, dias até acabar, data de recompra)

## Fase 3: Application Layer — DTOs e Use Cases de Usuários (High Priority)
- [ ] Criar DTOs de User (Create, Update, Output)
- [ ] Criar use case: CreateUser
- [ ] Criar use case: UpdateUser
- [ ] Criar use case: ListUsers

## Fase 4: Application Layer — Use Cases de Locais e Medicamentos (High Priority)
- [ ] Criar DTOs de Location (Create, Update, Output)
- [ ] Criar use case: CreateLocation
- [ ] Criar use case: UpdateLocation
- [ ] Criar use case: DeleteLocation
- [ ] Criar use case: ListLocations (filtrar por tipo: storage/purchase)
- [ ] Criar DTOs de Medication (Create, Update, Output)
- [ ] Criar use case: CreateMedication
- [ ] Criar use case: UpdateMedication
- [ ] Criar use case: DeleteMedication
- [ ] Criar use case: ListMedications

## Fase 5: Application Layer — Use Cases de Prescrições (High Priority)
- [ ] Criar DTOs de Prescription (Create, Update, Output — com schedule JSON flexível)
- [ ] Criar use case: CreatePrescription
- [ ] Criar use case: UpdatePrescription
- [ ] Criar use case: DeletePrescription
- [ ] Criar use case: ListPrescriptions (por usuário)

## Fase 6: Application Layer — Use Cases de Estoque e Notificações (High Priority)
- [ ] Criar DTOs de Stock (Adjust, Output, Alert)
- [ ] Criar use case: AdjustStock (incrementar/decrementar via botões +/-)
- [ ] Criar use case: CheckStockAlerts (usa StockForecastService, envia para grupo WhatsApp)
- [ ] Criar use case: RegisterPurchase (atualiza estoque após compra)
- [ ] Criar use case: SendDoseReminder (envia WhatsApp individual + decrementa estoque)
- [ ] Criar use case: SendStockAlert (envia WhatsApp para grupo configurado em AppSettings)

## Fase 7: Infrastructure Layer (High Priority)
- [ ] Criar conexão SQLite (engine, session factory)
- [ ] Criar SQLModel models com UUID (User, Medication, Location, Prescription, Stock, AppSettings)
- [ ] Criar Mappers (DB model ↔ Domain entity) para cada entidade
- [ ] Implementar SqlModelUserRepository
- [ ] Implementar SqlModelMedicationRepository
- [ ] Implementar SqlModelLocationRepository
- [ ] Implementar SqlModelPrescriptionRepository
- [ ] Implementar SqlModelStockRepository
- [ ] Implementar WahaNotificationService (HTTP client para WAHA API, suporte individual + grupo)
- [ ] Implementar ReminderScheduler (APScheduler: agendar lembretes + check estoque diário)

## Fase 8: Presentation Layer — Backend (High Priority)
- [ ] Criar main.py (composição, DI wiring, lifespan com scheduler, routers, static files)
- [ ] Criar dependencies.py (injeção de repositórios, services e use cases)
- [ ] Criar router pages.py (dashboard geral)
- [ ] Criar router users.py (CRUD)
- [ ] Criar router medications.py (CRUD catálogo)
- [ ] Criar router locations.py (CRUD locais: farmácias, gavetas, etc.)
- [ ] Criar router prescriptions.py (CRUD prescrições com schedule flexível)
- [ ] Criar router stock.py (ajuste +/-, alertas, registrar compra)
- [ ] Criar router settings.py (configurações gerais: grupo WhatsApp, etc.)

## Fase 9: Presentation Layer — Frontend (High Priority)
- [ ] Criar base.html (layout, nav: Dashboard, Usuários, Medicamentos, Locais, Prescrições, Estoque, Config)
- [ ] Criar style.css (design limpo, moderno, responsivo, mobile-first, dark mode ready)
- [ ] Criar index.html — Dashboard geral:
  - Medicamentos por pessoa (apelido) com horários
  - Estoque: quantidade + dias restantes + indicador cor (verde >15d, amarelo 5-15d, vermelho <5d)
  - Alertas de compra (needs_reorder)
  - Próximos lembretes do dia
- [ ] Criar users/ templates (list, form)
- [ ] Criar medications/ templates (list com estoque +/-, form, edit_form, card)
- [ ] Criar locations/ templates (list, form — com campos: nome, endereço, site, telefone, tipo)
- [ ] Criar prescriptions/ templates (list, form — com selects de user, medication, locations + formulário de schedule dinâmico)
- [ ] Criar stock/ templates (overview com alertas, registrar compra)
- [ ] Criar settings/ templates (general.html — campo para ID do grupo WhatsApp)
- [ ] Testar fluxo completo end-to-end

## Fase 10: Testes (Medium Priority)
- [ ] Criar repositórios fake in-memory para testes
- [ ] Criar conftest.py com fixtures
- [ ] Testes unitários: entidades e value objects
- [ ] Testes unitários: StockForecastService (com frequências variáveis)
- [ ] Testes unitários: use cases com repos fake
- [ ] Testes integração: API endpoints com TestClient

## Fase 11: Polimento (Medium Priority)
- [ ] Validações de formulário com feedback visual
- [ ] Empty states para todas as telas
- [ ] Favicon e meta tags
- [ ] Atualizar README.md com instruções completas (setup, dev, docker, uso)
- [ ] Seed data: criar Paulo e Tamara como usuários iniciais + locais padrão (Gaveta 1 Paulo, Gaveta 2 Paulo, Geladeira, Cozinha, Banheiro)

## Fase 12: Deploy no Dokploy (Medium Priority)
- [ ] Configurar domínio remedio.paulobof.com.br no Dokploy (porta 3000, HTTPS LetsEncrypt)
- [ ] Configurar env vars de produção no Dokploy (WAHA_API_URL, WAHA_API_KEY, DATABASE_URL, DEBUG)
- [ ] Testar deploy e acesso via https://remedio.paulobof.com.br

## Low Priority (Futuro)
- [ ] Histórico de estoque (log de ajustes e compras)
- [ ] Relatório de consumo mensal por medicamento
- [ ] Notificação de re-lembrete se estoque zerou

## Completed
- [x] Projeto inicializado com uv
- [x] Dependências base instaladas (fastapi, sqlmodel, jinja2, ruff)
- [x] Project enabled for Ralph

## Notes
- Existem arquivos da estrutura antiga em app/ que devem ser REMOVIDOS na Fase 0
- Todas as entidades usam UUID como primary key (nunca int auto-increment)
- Usuários iniciais: Paulo e Tamara
- Locais iniciais: Gaveta 1 Paulo, Gaveta 2 Paulo, Geladeira, Cozinha, Banheiro
- WAHA API URL configurada via .env (não hardcoded)
- O estoque decrementa automaticamente quando o lembrete WhatsApp é enviado
- Usuário ajusta estoque manualmente com botões +/- na tela do medicamento
- A previsão de estoque considera TODAS as prescrições ativas + frequência de cada uma
- Alertas de estoque enviados para GRUPO WhatsApp (ID configurável em Settings)
- Lembretes de dose enviados para o USUÁRIO individual
- Frequência da prescrição é 100% personalizável (JSON flexível)
- Toda comunicação (UI, WhatsApp) em Português Brasileiro
- Scheduler (APScheduler) é ALTA prioridade — sem ele o app não envia lembretes
- Update this file after each major milestone
