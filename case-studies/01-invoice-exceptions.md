# Applied scenario: invoice exception management

**Illustrative worked example | Synthetic assumptions only | Not an employment case study or measured business result**

## The question

A shared services finance team wants to reduce the time and effort required to resolve invoice exceptions without weakening payment controls. The temptation is to begin by asking how an AI agent can resolve exceptions. I would begin by asking why exceptions occur, which ones need human judgment and which could be prevented altogether.

## Decision Canvas: initial view

| Lens | Initial assessment |
|---|---|
| Value | Reduce exception handling effort and elapsed resolution time without increasing incorrect payments or weakening controls. |
| People | Accounts payable analysts, procurement, suppliers, approvers, finance controls, technology and data teams. Include frontline analysts in discovery and pilot reviews. |
| Process | Invoice receipt → validation → matching → exception queue → investigation → authorized approval or correction → posting. Determine how delays vary by exception type and handoff. |
| Technology | Compare prevention, standard work, deterministic routing and AI-assisted classification. Do not assume autonomous resolution is required. |
| Governance | Protect financial and supplier data; enforce approval and payment authority; maintain audit history, access controls and human escalation. |

## Synthetic planning assumptions

These numbers are invented for testing the model. They are not benchmark values or findings from actual process mining.

| Input | Assumption |
|---|---:|
| Invoices per month | 10,000 |
| Exception rate | 20% |
| Exceptions per month | 2,000 |
| Average active handling time per exception | 20 minutes |
| Median elapsed exception resolution time | 48 hours |
| Loaded labor cost | $60/hour |
| Illustrative target handling time | 12 minutes |
| Illustrative target median elapsed time | 36 hours |

Potential causes to investigate: missing purchase order references, master-data errors, pricing discrepancies, inconsistent routing and approval delays. These are hypotheses, not observed findings. Request an event log with case ID, activity, timestamp, exception category and outcome; check completeness, event ordering, timezone, duplicate records and whether active handling time is measured separately from waiting time.

## Compare alternatives

| Option | Potential contribution | Limitation / decision |
|---|---|---|
| Current state | No implementation effort | Baseline comparator; delays continue if assumptions are correct |
| Process improvement | Clear ownership, supplier guidance, master-data fixes, standard exception categories | Test first; could prevent exceptions rather than merely process them faster |
| Rules-based workflow | Route known exception types and flag missing fields | Requires stable rules and authoritative data; investigate after standardization |
| AI-assisted classification | Suggest a category and draft a summary for human review | Evaluate on representative cases; no financial transaction authority |
| Autonomous AI agent | Could investigate complex multi-step cases | Not justified yet; elevated control, integration and evaluation burden |

Initial decision: authorize discovery and a limited pilot, not a production rollout. Test process-only improvement and deterministic routing before adding AI assistance for residual ambiguous cases. Keep payment approval and supplier bank details changes outside the prototype.

## Pilot design and governance

Use a synthetic dataset for the portfolio demonstration. An actual enterprise pilot would use approved, minimized, representative data under existing policies. Compare baseline, redesigned process and optional AI assistance. Evaluate handling time, category accuracy, false routing, human overrides, rework and control exceptions. Illustrative thresholds: average active handling time at most 12 minutes; median elapsed time at most 36 hours; AI classification macro-F1 at least 0.85 on a held-out labeled sample; no unauthorized payments, master-data writes or access; every consequential action recorded and approved by an authorized person. These thresholds require stakeholder agreement and sufficient samples; zero observed incidents in a pilot does not establish zero risk.

| Risk | Proposed control | Accountable role |
|---|---|---|
| Incorrect classification | Confidence-independent escalation rules for high-risk categories; human review; test category-level errors | AP process owner |
| Unauthorized financial action | Read-only prototype; existing approved ERP workflows remain authoritative | Finance controls owner |
| Sensitive data exposure | Minimized inputs, role-based access, approved environments and retention | Data/security owner |
| Low adoption or hidden rework | Analyst feedback, training and measurement of downstream rework | AP operations lead |
| Degraded performance | Monitoring, periodic evaluation, manual fallback and rollback | Technology owner |

Conceptual design: approved invoice/event inputs → validation and rules-based routing → optional AI suggestion for selected ambiguous cases → human review → existing ERP approval workflow. A decision log captures routing rationale, review outcome and exceptions. No live system integration is claimed.

## Value model

Baseline active handling effort = 2,000 × 20 / 60 = 666.67 hours/month.

At 12 minutes per exception and unchanged volume: 400 hours/month. Potential released capacity = 266.67 hours/month, or 3,200 hours/year. At $60/hour, its annual gross capacity equivalent is $192,000.

| Cost / benefit input | Illustrative value |
|---|---:|
| Annual gross capacity equivalent | $192,000 |
| One-time implementation | $80,000 |
| Annual operating cost | $30,000 |
| Annual recurring net capacity-equivalent value | $162,000 |
| First-year net capacity-equivalent value, assuming full year at target | $82,000 |

This is not a cash savings claim or investment recommendation. If only 50% of released capacity can be productively redeployed or monetized, the annual gross equivalent becomes $96,000 and first-year net equivalent becomes negative $14,000. Ramp-up, exception prevention, quality impacts, risk and volume changes are not modeled. Avoid double-counting avoided exceptions and reduced handling time: calculate both using the final residual volume. Finance must validate benefit realization before treating capacity as a monetary outcome.

## Next experiment

Generate a reproducible synthetic event log and compare interventions using process and decision metrics. Test the sensitivity of the value model and identify what evidence would change the recommendation. Document assumptions, negative results and control failures. Do not publish an AI solution simply to include AI in the case.

**Status:** conceptual example only. No dataset, application, pilot, process-mining analysis or real benefit measurement has been completed yet.

For a more detailed alternatives comparison and incremental value analysis, see [applied technology decision](02-invoice-technology-decision.md).
