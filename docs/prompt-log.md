# PayLink — AI Prompt Log

**Phase:** 1 — Requirements and design  
**Scope:** Person 2 — Domain & Data Design  
**Period:** 23–24 November 2026  
**Source of record:** [PayLink — Prompt Log (Google Doc)](https://docs.google.com/document/d/1_DIdJBIppVSt005AG1OU7FWIcaOpw3CODzkafIsVv10/edit)

## Purpose and review standard

This log documents how AI assisted with the PayLink domain model, database model, use-case model, and monetary convention. Entries record **what was requested**, **what the AI produced**, **what was verified**, and **what was corrected**. Generating code is not evidence that the code is correct.

> **Authenticity note:** The ERD and use-case prompts below are transcribed in full from the latest Google Doc. Earlier domain-stage prompt text could not be recovered verbatim from that document and is labeled **reconstructed**. Do not present reconstructed text as an exact historical prompt. Exact model identifiers were not recorded for all interactions; those entries say so rather than guessing.

### Deliverables referenced

- [`docs/design/domain-class.puml`](design/domain-class.puml) — UML domain class diagram.
- [`docs/design/er-diagram.puml`](design/er-diagram.puml) — Crow's Foot ERD.
- [`docs/design/use-case.puml`](design/use-case.puml) — UML use-case diagram.
- [`docs/design/money-decimal-convention.md`](design/money-decimal-convention.md) — monetary data convention.

---

## 01 — Identify domain classes and relationships

**Date:** 2026-11-23  
**Author:** Person 2  
**Stage:** Domain modeling  
**Tools:** ChatGPT (specific model not recorded)

### Prompt — reconstructed, not verbatim

> Context/Role: Act as a software engineer specializing in domain modeling. Task: identify the PayLink conceptual classes and then their associations and multiplicities using Member 1's Requirements Pack. Constraints: ledger-based wallet accounting, exact Decimal money values, no database-only or infrastructure classes, include Hold, Payment, LedgerEntry, Biller, FeeRule, Agent and auditing; mark assumptions. Expected Output: class candidate list, responsibilities, multiplicities and PlantUML class source.

### AI output

The AI identified 21 domain classes and proposed their attributes, responsibilities, and relationships across customer/account/wallet, billers, inquiries, payments, holds, ledger, status history, fees, agents, audit, notifications, and reconciliation.

### Review and verdict

**Fixed / reviewed.** Wallet Available and Held balances needed to be marked as *derived from LedgerEntry*, not separately overwritten. Cardinality assumptions and audit requirements had to be identified explicitly. The model was not treated as final merely because all classes were connected.

**Resulting artifact:** `docs/design/domain-class.puml`

---

## 02 — Refine and render the domain class diagram

**Date:** 2026-11-23  
**Author:** Person 2  
**Stage:** UML refinement and syntax validation  
**Tools:** ChatGPT (specific model not recorded), PlantUML Online

### Prompt — reconstructed from the documented refinement step

> Review and refine the previously generated PayLink UML Domain Class Diagram. The PlantUML code renders successfully, but the resulting diagram is too large and difficult to read. Preserve all 21 domain classes, important attributes, methods, justified relationships, multiplicities and two compositions. Move lengthy notes out of the diagram, keep financial invariants, reduce enumeration clutter, and improve layout without altering business rules. Return full valid PlantUML and assumptions.

### AI output

The refined model grouped the 21 classes into five packages and reduced expanded enumerations to four. The generated model retained 29 associations and two compositions while shortening explanatory notes.

### Error found → correction

**Fixed — syntax error and unreadable presentation.** The generated source repeatedly used `subtitle Phase 1 | Refined UML Model`, which the PlantUML renderer rejected. That directive was removed and the title was rendered using a supported multiline title. Another render displayed nearly invisible text because of incompatible light font/background settings; explicit dark text colors corrected the contrast.

**Verification:** The diagram rendered in PlantUML Online after the corrections. Rendering confirms syntax and visibility, not that every assumed business cardinality is approved.

**Resulting artifact:** `docs/design/domain-class.puml`

---

## 03 — Generate relational ER diagram

**Date:** 2026-11-24  
**Author:** Person 2  
**Stage:** Logical database design  
**Tools:** ChatGPT (specific model not recorded), PlantUML Online

### Prompt — verbatim from the latest Google Doc

Act as a database designer specializing in relational database modeling.

**Context:**

We are developing PayLink, an Egyptian digital-wallet and bill-payment backend. We have already created a UML Domain Class Diagram.

**Task:**

Generate a complete Entity-Relationship Diagram (ERD) for PayLink using PlantUML Crow's Foot notation.

**Input:**

Use the attached PayLink Requirements Pack, the original project brief, and our existing Domain Class Diagram.

**Constraints:**

1. Create at least 10 relational database tables.
2. Include customers, accounts, agents, wallets, ledger entries, top-ups, billers, biller services, payments, holds, fee rules, promotions, commissions, payment status history, notifications, audit logs, and reconciliation records where justified.
3. Identify primary keys (PK) and foreign keys (FK).
4. Show relationships with accurate cardinalities and optionality.
5. Use `DECIMAL(18,2)` for all EGP money amounts; never FLOAT, DOUBLE, or REAL.
6. Use exact decimal types for percentages and commission rates.
7. Represent Available and Held balances through ledger entries, not independently updated wallet balance columns.
8. Enforce unique idempotency keys to prevent duplicate payments.
9. Preserve payment history and immutable financial ledger records.
10. Include suitable UNIQUE, NOT NULL, CHECK, and referential-integrity constraints.
11. Ensure agent commissions are linked to qualifying payments.
12. Ensure audit records can represent both financial movements and administrative actions.
13. Do not automatically create one table per domain class; add tables only where persistence is justified.
14. Do not invent functionality beyond the requirements.
15. Keep the diagram readable by grouping related tables.
16. Clearly identify assumptions where the requirements do not specify a cardinality or implementation detail.

**Expected Output:**

1. Provide a short table listing each proposed database table and its purpose.
2. Generate a complete, valid PlantUML ER diagram using Crow's Foot relationships.
3. Use only PlantUML-supported syntax.
4. Begin with `@startuml` and end with `@enduml`.
5. Do not use the `subtitle` command.
6. List important database constraints separately.
7. Identify unresolved assumptions and map the major tables to their related FR IDs.

Ensure the PlantUML code is ready to paste directly into the online editor.

### AI output

The AI proposed **25 relational tables**, organized into seven functional areas, with primary and foreign keys, Crow's Foot relationships, payment idempotency, derived ledger balances, notification attempts, audit logs, and settlement reconciliation.

### Error found → correction

**Fixed — missing foreign key.** The ERD linked `accounts` with `payment_limit_policies` but omitted the implementing `policy_id` foreign-key attribute from `accounts`. The attribute was added. The `ledger_entries`–`audit_logs` relationship was reviewed for the requirement that each ledger entry have a corresponding audit record. Text colors were also adjusted for legibility. Database transactions, lifecycle enforcement, and financial audit completeness remain implementation controls rather than properties guaranteed by a diagram alone.

**Resulting artifact:** `docs/design/er-diagram.puml`

---

## 04 — Generate UML use-case diagram

**Date:** 2026-11-24  
**Author:** Person 2  
**Stage:** Actor and functional interaction modeling  
**Tools:** ChatGPT (specific model not recorded), PlantUML Online

### Prompt — verbatim from the latest Google Doc

**Context / Role**

Act as a software engineer specializing in UML Use-Case Diagrams.

We are developing PayLink, an Egyptian digital wallet and bill-payment backend.

**Task**

Generate a complete UML Use-Case Diagram using PlantUML, based on Member 1's Requirements Pack.

**Input**

Use:
1. The original PayLink project brief.
2. Member 1's Requirements Pack containing 51 user stories.
3. The existing Domain Class Diagram and ER Diagram for naming consistency.

**Constraints**

1. Identify actors from the stakeholders and user stories, distinguishing human actors from external systems.
2. Use a clearly labeled PayLink system boundary.
3. Include the important functional requirements FR-1 through FR-26 and FR-28 where applicable.
4. FR-27 is optional and has no corresponding final user story; do not include it unless justified.
5. Use `<<include>>` only for required, reusable use-case behavior.
6. Use `<<extend>>` only for genuinely optional or conditional behavior.
7. Ensure UML include and extend arrows point in the correct directions.
8. Do not model individual payment states as separate user cases.
9. Do not create separate use cases for every technical operation or database action.
10. Keep the diagram at the user-goal level rather than reproducing all 51 stories as separate use cases.
11. Preserve clear associations between each actor and their relevant use cases.
12. Avoid invented functionality.
13. If a use case is internal automated behavior, ensure it is connected appropriately rather than inventing an actor for the PayLink system itself.
14. Keep the PlantUML diagram readable by grouping related use cases.
15. Do not use the unsupported `subtitle` command.
16. Use explicit dark font colors on a light background to ensure readability.

**Expected Output**

1. First, return a table: Actor | Use Cases | Related FR IDs.
2. Then generate a complete PlantUML Use-Case Diagram, beginning with `@startuml` and ending with `@enduml`.
3. Use valid PlantUML syntax compatible with the online editor.
4. Add a short verification table mapping FR IDs to use cases.
5. Identify missing requirements, assumptions, and questionable include/extend relationships.

Do not include lengthy explanatory notes inside the diagram.

### AI output

The AI modeled Customer, Agent, System Administrator, Support Employee, Finance & Accounting, External Biller System, and Notification Provider. Use cases covered registration, top-ups, bill inquiry/payment, callbacks, unknown-payment re-query, notifications, admin configuration, support, ledger, and reconciliation.

### Error found → correction

**Fixed — use-case semantics and output count.** The notification-retry extension was clarified with a delivery-failed condition, the Finance role was connected to reconciliation for oversight, and asynchronous notification triggering was documented. The AI's summary said **30 use cases**, although its PlantUML contained **32**. This was corrected in the review.

**Resulting artifact:** `docs/design/use-case.puml`

---

## 05 — Record exact money and rounding conventions

**Date:** 2026-11-24  
**Author:** Person 2  
**Stage:** Architecture decision / financial data design  
**Tools:** ChatGPT (GPT-6)

### Prompt — reconstructed from the recorded request

> Final task — Money/Decimal Convention. Document the monetary standards consistently across the PayLink Domain Class Diagram and ERD: exact decimal types, EGP precision, rounding, commission calculation, signed immutable ledger postings, and derived wallet balances.

### AI output

The draft specified an application exact-decimal type (`Decimal` / `BigDecimal`), EGP amounts as SQL `DECIMAL(18,2)`, rates as `DECIMAL(9,6)`, and no `float`, `double`, or `real` for money. It proposed `ROUND_HALF_UP` and a two-decimal fee/commission convention.

### Review and verdict

**Fixed — decision status.** The review separated still-open approvals (rounding mode and precise posting conventions) from requirements question Q5 (single-payment limit based on bill amount; daily limit based on total charged) and Q8 (zero commission when the actual service fee is zero). **Caution:** in the available requirements PDF these appear in a *Proposed default* column; treat them as approved only if the team has subsequently finalized them.

**Resulting artifact:** `docs/design/money-decimal-convention.md`

---

## 06 — Review and export the prompt log

**Date:** 2026-11-24  
**Author:** Person 2  
**Stage:** Design documentation  
**Tools:** ChatGPT (GPT-6), Google Docs

### Prompt — verbatim

> Check this document structure and add my input there; you had all the prompts and output.

### AI output

The original seven-column Google Docs prompt-log table was populated with Person 2 design interactions. After the layout became difficult to read, it was redesigned into individual entries with prompts, AI output summaries, and correction verdicts. This Markdown version preserves that entry-based structure for the Git repository.

### Review and verdict

**Accepted with qualifications.** Actual full prompts are preserved where available, domain-stage reconstructions are labeled, and missing specific model identifiers are not fabricated. The log documents at least two concrete AI mistakes and their corrections.

---

## Verification checklist

- [x] Six meaningful AI-assisted interactions documented for Person 2.
- [x] At least two concrete AI mistakes and corrections documented (PlantUML `subtitle` error; missing ERD policy FK; incorrect use-case count).
- [x] Prompt text and output summaries distinguish verbatim records from reconstruction.
- [x] Artifacts cross-referenced at their intended repository paths.
- [ ] Confirm exact earlier AI model identifiers, if required for grading.
- [ ] Confirm team approval of all provisional requirements decisions.
- [ ] Add other team members' interactions to this log before final submission.

> When committing AI-authored work, mention AI assistance in the commit message or pull request description as required by the project brief. This log documents design review, not automated test success.
