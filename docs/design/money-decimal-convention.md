# PayLink — Money and Decimal Convention

**Status:** Proposed for team approval (Phase 1)

## Decision

- Represent every Egyptian-pound monetary amount as `DECIMAL(18,2)` in the relational database, including bill amounts, fees, holds, top-ups, ledger entries, commissions, and payment totals.
- Use an exact-decimal application type (`Decimal` or `BigDecimal`), never binary floating-point `float`, `double`, or `real` for money.
- Store fractional fee and commission rates as `DECIMAL(9,6)` with a **0-to-1 fractional representation**, e.g. 1.5% = `0.015000` and 40% = `0.400000`. Apply `CHECK (rate >= 0 AND rate <= 1)` where appropriate.
- Currency is `EGP` (`CHAR(3)` in the database). Never mix currencies in a wallet or ledger calculation.
- Proposed rounding rule: round calculated monetary amounts to two decimal places using **ROUND_HALF_UP**. Perform intermediate calculations in exact decimal precision; round once at the designated posting boundary. Confirm this policy with the team before implementation.
- Use signed `DECIMAL(18,2)` ledger entries. Wallet **Available** and **Held** balances must be *derived* from immutable ledger entries, not stored as independent editable wallet balance columns.
- A hold transfers value between Available and Held buckets atomically; settling or releasing the hold posts the corresponding signed movements. A payment with status `Unknown` retains its held funds until its outcome is resolved.
- Enforce unique payment idempotency keys, atomic posting, and sufficient concurrency control to prevent duplicate charges and negative available balances.

## Worked examples

**Percentage fee:** `150.00 × 0.015000 = 2.25 EGP`.

**Agent commission:** `2.25 × 0.400000 = 0.90 EGP` (for a qualifying completed agent payment).

**Example hold of EGP 152.25:**

| Balance bucket | Signed ledger amount (EGP) |
| --- | ---: |
| Available | -152.25 |
| Held | +152.25 |

The two movements must be committed atomically. A hold release reverses them; a completed charge consumes the held amount according to the payment settlement rules.

## Mapping to PayLink design artifacts

- Domain Class Diagram: `Decimal` for all monetary fields; `/availableBalance` and `/heldBalance` are derived.
- ER Diagram: `DECIMAL(18,2)` for EGP amounts, `DECIMAL(9,6)` for fractional rates, signed immutable ledger entries.
- Use-Case Diagram: monetary rules are internal constraints of payment, top-up, commission, and reconciliation use cases, not separate end-user goals.

## Approval checklist

- [ ] Confirm `ROUND_HALF_UP` and the point at which fees and commissions are rounded.
- [ ] Confirm the ledger posting convention for fee income, final charges, hold releases, and agent commissions.

## Already decided (cross-referenced from requirements.md §6)

- Limits: single-payment limit uses the bill amount; daily limit uses the total charged (amount + fee). — Decision Q5
- Agent commission during a zero-fee promotion: commission = 0 (40% of 0 fee). — Decision Q8
