# PayLink

**A requirements-driven backend for an Egyptian digital wallet and bill-payment platform.**

PayLink is a university Software Design & Architecture project inspired by the operational challenges of wallet and bill-payment services in Egypt. Customers fund wallets and pay electricity, water, mobile, and internet bills; agents can collect cash and facilitate payments. The system must handle uncertainty, failed integrations, duplicate requests, and accurate financial accounting.

**Phase 1** includes the requirements pack, design diagrams, and a Docker and CI foundation. The application exposes `GET /health`. Wallet and bill-payment functionality is planned for Phase 2.

## Technology stack

- **Backend:** Python 3.12 with FastAPI and Uvicorn.
- **Database:** PostgreSQL 16.
- **Local development and CI:** Docker Compose and GitHub Actions.

## Run locally

Start Docker Desktop, then run these commands from the repository root in PowerShell.

```powershell
docker compose -p paylink up -d --build --wait
Invoke-RestMethod http://localhost:8000/health
```

Both `app` and `db` should be healthy, and the endpoint should return `{"status":"ok"}`. Run `docker compose -p paylink down` to stop the stack.

## Project scope

- Customer accounts with Basic and Verified levels, configurable payment limits, and support controls.
- Customer and agent wallets funded by simulated card top-ups or agent cash top-ups.
- Biller catalog, service-specific inputs, bill inquiries, and fee calculations (fixed, percentage, tiered, and promotions).
- Wallet-funded payments with idempotency, funds holds, status history, and handling for failed, delayed, and asynchronous biller responses.
- Agent commission on qualifying completed payments, payment notifications, financial audits, and reconciliation against biller settlement data.
- Configurable fees and limits, support searches, and daily business reports where applicable.

### Financial invariants

1. **Never use floating-point money.** Store EGP amounts as `DECIMAL(18,2)` and percentage/rate values as exact decimals, e.g. `DECIMAL(9,6)`.
2. **Wallet balances are derived.** Calculate Available and Held balances from immutable, signed ledger entries; do not maintain separate mutable wallet balance columns.
3. **No duplicate charges.** Enforce unique payment idempotency keys and process duplicate callbacks idempotently.
4. **Never spend unavailable funds.** Posting and hold transfers must be atomic, and available balances cannot become negative.
5. **Unknown is not Failed.** Retain held funds while an uncertain payment is investigated or re-queried; release/consume funds only through valid lifecycle transitions.
6. **Audit money movements.** Every posted ledger movement requires a corresponding audit record; administrative changes also require audit trails.

See [`docs/design/money-decimal-convention.md`](docs/design/money-decimal-convention.md) for the proposed rounding and posting policy. The requirements pack's question Q5 uses bill amount for the single-payment limit and total charged (bill + fee) for the daily limit. Q8 proposes zero agent commission when a promotion reduces the fee to zero. See [the decisions log](docs/requirements.md#6-questions-ambiguities-and-decisions) for approval status.

## Documentation

| Document | Purpose |
| --- | --- |
| [`docs/requirements.md`](docs/requirements.md) | Functional requirements, user stories, NFRs, and open design decisions |
| [`requirements.pdf`](requirements.pdf) | PDF copy of the requirements pack |
| [`docs/design/domain-class.puml`](docs/design/domain-class.puml) | Conceptual classes and relationships |
| [`docs/design/er-diagram.puml`](docs/design/er-diagram.puml) | Logical database entities, keys, and cardinalities |
| [`docs/design/use-case.puml`](docs/design/use-case.puml) | Actors, system boundary, and use cases |
| [`docs/design/sequence-pay-bill.puml`](docs/design/sequence-pay-bill.puml) | Wallet bill payment flow |
| [`docs/design/sequence-refund-failed-payment.puml`](docs/design/sequence-refund-failed-payment.puml) | Release of held funds after payment failure |
| [`docs/design/state-payment-lifecycle.puml`](docs/design/state-payment-lifecycle.puml) | Payment states and allowed transitions |
| [`docs/architecture-hexagonal-modular-monolith.puml`](docs/architecture-hexagonal-modular-monolith.puml) | Module boundaries and ports |
| [`docs/design/money-decimal-convention.md`](docs/design/money-decimal-convention.md) | Monetary precision, rounding, and ledger conventions |
| [`docs/prompt-log.md`](docs/prompt-log.md) | Prompts, AI-generated outputs, critical review, and corrections |

## Repository layout

```text
.
├── README.md
├── requirements.pdf
├── docs/
│   ├── architecture-hexagonal-modular-monolith.puml
│   ├── prompt-log.md
│   ├── requirements.md
│   └── design/
│       ├── domain-class.puml
│       ├── er-diagram.puml
│       ├── money-decimal-convention.md
│       ├── sequence-pay-bill.puml
│       ├── sequence-refund-failed-payment.puml
│       ├── state-payment-lifecycle.puml
│       └── use-case.puml
├── app/                    # FastAPI application scaffold
├── tests/                  # Health endpoint test
├── .github/workflows/      # GitHub Actions CI
├── Dockerfile              # Application image
└── docker-compose.yml      # Application and PostgreSQL
```

## Quality targets from the requirements pack

- **Correctness (NFR-1):** zero double charges and zero negative available balances in specified concurrency/duplicate tests.
- **Performance (NFR-2):** target 100 processed payments per second for 60 seconds against the Docker Compose stack.
- **Resilience (NFR-3):** one failing biller must not stop successful payments to other billers.
- **Modifiability (NFR-4):** adding or changing a biller should be isolated to biller integration and configuration.
- **Auditability (NFR-5):** 100% of money movements have matching audit records.
- **Testability (NFR-6):** at least 70% domain-logic line coverage in CI, including automated hard-case tests.

These are **requirements/acceptance targets**, not claims that the current repository already meets them.

## Working with the diagrams

The UML source files use [PlantUML](https://plantuml.com/). Open any `.puml` file in a PlantUML-enabled editor or paste its content into the [online renderer](https://www.plantuml.com/plantuml/uml/). Commit the editable `.puml` sources; image exports are optional supporting material.

## Collaboration workflow

Work on a dedicated branch, review changes in a pull request, and merge approved work into `main`:

```bash
git switch main
git pull
git switch -c feature/your-feature
# edit files
git add <changed-paths>
git commit -m "docs: describe the change"
git push -u origin feature/your-feature
```

Use descriptive commit messages and identify significant AI assistance in the commit message or linked prompt log, as required by the project brief. Keep credentials and real customer data out of the repository and AI prompts.

## Current milestones

- **Phase 1:** requirements, design models, and documented AI-assisted decisions and corrections.
- **Phase 2:** implementation, biller integrations, database persistence, automated tests, Docker Compose, CI, and quality verification.

For scope and priority, [the requirements pack](docs/requirements.md) is authoritative. Items marked proposed in its decisions section require team confirmation before being treated as approved architecture.
