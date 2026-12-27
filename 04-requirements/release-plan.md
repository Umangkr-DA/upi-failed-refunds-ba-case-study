# Release plan

Prioritised with MoSCoW; releases follow priority. No effort estimates are claimed: this is an independent case study with no delivery team.

| Release | Stories | Delivers | Needs |
|---|---|---|---|
| **1 (MVP)** | US-01, 02, 04, 05, 07, 08, 10 | Deadline by payment type, live status, overdue flag, one-tap escalation, compensation due, confirmation when compensation is credited | Payment classification (FR-1), status feed from banks/NPCI including a compensation-credit signal (or deadline-only fallback), complaint creation |
| **2** | US-03, 06, 09, 11, 14 | Reminders, one timeline, rule explanation, change alerts, agent view | Release 1 data model; notification service; support tooling |
| **3** | US-12, 13 | Ombudsman guidance, exported case summary | Content review; export service |

## Gates between releases
- **Before release 1:** the bank partner confirms it can send a compensation-credit signal (needed for US-08); FR-8 compensation rule agreed with the bank partner (open item 1 is resolved from OC 93; a partner must still confirm).
- **Before release 2:** pilot review of the metrics in [metrics-risks.md](metrics-risks.md): contacts per case, escalation within 1 day, compensation visibility.
- **Fallback:** if banks do not share status data, ship release 1 as a deadline-only card (US-01, 10) and add status when data is available.

## Why this order
**Why US-08 is in Release 1:** without it, a customer who has been paid would still see "Compensation due" indefinitely, so a compensation case could never close. Dependency: a bank must be able to send a credit signal; confirm this with the bank partner before committing (see below).

Release 1 removes all four pain points (P1 to P4) in the smallest form. Release 2 adds trust and convenience; release 3 is useful but not essential.
