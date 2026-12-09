# Process Intelligence & Process Excellence
**Shweta Gajbhiye | Technology & Enterprise Transformation Leader | Working draft v0.6**

*Value-led. People-centric. Process-driven. Technology-enabled. Governance-embedded.*

## My perspective

I believe meaningful process transformation begins with understanding how work actually happens, rather than how we assume it happens. Process Intelligence helps us uncover the realities of enterprise operations; Process Excellence helps us challenge existing practices, remove unnecessary complexity and design better ways of working.

Technology should not merely accelerate an inefficient process. I want teams to combine evidence, frontline experience and curiosity to understand the problem before committing to a solution. A process model is a conversation starter, not a substitute for understanding people or the business context.

## 1. Start with a value stream, not a tool

Agree the customer or business outcome, scope boundaries, case unit, start and end events, process owner, control obligations and measures of success. A process map documents an intended or observed workflow; process mining reconstructs patterns from recorded events; task mining examines selected interactions at task level; process analytics measures behavior and performance. Each has limitations. A missing event is not proof that work did not happen. Task-level observation requires a clear purpose, appropriate authorization, minimization and employee consultation where applicable; do not use it for covert individual surveillance.

| Question | Evidence to seek | Decision |
|---|---|---|
| Where is the outcome being lost? | Customer outcomes, SLA, cost, defects, frontline interviews | Define a bounded problem |
| How does work actually flow? | Event logs, direct observation, walkthroughs | Discover variants and exceptions |
| Why might variation occur? | Case attributes, rules, stakeholder evidence | Test competing root-cause hypotheses |
| What can be prevented or simplified? | Demand and failure analysis, control review | Redesign before automation |
| What technology is warranted? | Stable task rules, data, alternatives and economics | Use the technology decision framework |
| Has the process improved? | Comparable outcome and guardrail measures | Sustain, iterate or stop |

## 2. Evidence readiness and data contract

At minimum, a case-oriented log needs a case identifier, activity and timestamp; an event ID, event ordering, lifecycle state, source and version make analysis more reliable. Document case granularity (invoice versus exception), multiple exceptions per invoice, timezones, working hours, extraction boundaries, duplicate and missing records, event tie rules, open cases and late-arriving events. Avoid joining tables in ways that multiply events. Agree authorized fields and retention; use pseudonymous identifiers and aggregated results wherever possible. Preserve the original extract separately and document transformations. Use data owners to resolve discrepancies rather than silently impute events.

| Metric | Definition and caution |
|---|---|
| Volume | Cases in a defined population and window; distinguish arrivals from completions |
| Elapsed cycle time | End minus start for completed cases; disclose excluded open cases and calendar vs business time |
| Active handling | Sum of verified work intervals, with parallel work and rework handled explicitly; not elapsed time |
| Waiting | Gap between appropriate recorded activities; may contain unlogged work, so validate |
| Variant | Ordered activity sequence per case; document event tie handling |
| Rework | Repeat of a specified activity or return loop; distinguish legitimate iteration |
| Conformance | Compare traces with a reviewed model; deviations need context, not automatic blame |
| Quality | Defects, incorrect routing, control exceptions and downstream rework, with denominators |

Process mining includes discovery, conformance and enhancement. A directly-follows graph is useful for exploring frequent paths but is not a causal model or proof of all permitted behavior. In object-centric flows, a single case abstraction can distort many-to-many relationships; investigate object-aware modeling when material.

## 3. Six iterative practices

1. **Discover:** map value streams, reconcile observed and intended flow, involve frontline colleagues, agree evidence coverage.
2. **Diagnose:** segment by meaningful case mix, compare cycle-time distributions, inspect repeated activities and handoffs, test hypotheses using interviews and sample review. Correlation is not causation; avoid interpreting all variants as waste.
3. **Simplify:** remove duplicate or unnecessary activities, standardize categories and fix upstream inputs where appropriate. A mandated approval is not waste simply because it takes time.
4. **Redesign:** co-create target flow, exception paths, process ownership and fallback. Check controls and segregation of duties with control owners before removing or changing steps.
5. **Enable:** compare standard work, existing ERP configuration, deterministic automation, AI assistance and human-led alternatives. Use [Technology Decision Framework](01-technology-decision-framework.md); test residual ambiguity separately.
6. **Optimize:** use comparable cohorts, median/P90 elapsed times, active effort and quality, adoption and control evidence. Track actual productive capacity and benefits in the [Value Realization Framework](03-value-realization-framework.md). Revisit the process when demand, rules or technology change.

## 4. From observations to hypotheses

An observation such as repeated investigation is not itself the root cause. Possible explanations include unclear taxonomy, missing information, genuine complexity or logging artifacts. Write alternative hypotheses, expected evidence, a disconfirming observation and a named owner. Review cases with analysts, procurement and finance. Use five whys or cause-and-effect diagrams as facilitation tools, not proof. Test changes using a comparison design that controls case mix, volume and seasonality where practical. Monitor unintended consequences: faster routing can increase downstream queues or incorrect assignments.

## 5. Intervention decision and safeguards

| Finding | First intervention to test | Guardrail |
|---|---|---|
| Missing purchase-order references | Supplier guidance and upstream validation | Avoid rejecting legitimate non-PO invoices |
| Repeated handoff | Taxonomy and ownership clarity | Retain escalations and independent approvals |
| Stable routing logic | Existing ERP workflow or deterministic rule | Version rules, test overrides and fallback |
| Ambiguous documents | Offline AI-assisted classification | Representative labels, per-class quality, human review |
| Long approval gap | Review workload and approval design | Do not bypass authorized financial controls |

Every change requires a value hypothesis, process and benefits owner, affected people, technology rationale and controls. Hard control failures pause the experiment. Do not equate volume reduction with savings; prevention and handling time interact. Update the combined baseline-to-target model rather than adding overlapping benefit estimates.

## 6. Outputs and decisions

The minimum useful evidence pack is a process scope and data contract, an observed flow with limitations, prioritized hypotheses, redesigned flow, alternatives and decision record, measurement and control plan, and a review decision with owners. Approve discovery even when data is incomplete only if the evidence gap is explicitly owned; do not approve scale until value, readiness and required controls are supported. Scale documentation to risk and complexity.

Use the [Process Intelligence & Excellence Canvas](../templates/06-process-intelligence-excellence-canvas.md) and [worked synthetic example](../case-studies/06-invoice-process-intelligence.md). References: [process mining overview](https://doi.org/10.1007/978-3-031-08848-3_1), [Lean PDCA](https://www.lean.org/lexicon-terms/pdca/) and [research foundations](../research/01-foundations.md). The six practices and decision criteria are proposed synthesis, not validated standards.
