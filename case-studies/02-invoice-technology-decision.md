# Applied decision: selecting interventions for invoice exceptions

**Illustrative analysis | Synthetic planning assumptions | No actual deployment or measured results**

This extends the [invoice exception scenario](01-invoice-exceptions.md). The question is whether to approve a bounded experiment, not whether to authorize an AI system for production.

## 1. Decompose the problem

| Task or cause hypothesis | Candidate intervention | Why / what to verify |
|---|---|---|
| Missing PO reference | Supplier guidance, validation and process redesign | Prevent avoidable exceptions; check legitimate non-PO invoices and controls |
| Unclear exception ownership | Standard categories and routing ownership | Reduce handoffs; involve AP analysts and procurement |
| Known routing rules | ERP configuration or deterministic workflow | Evaluate existing capability first; verify correct and idempotent routing |
| Ambiguous invoice descriptions | Classical classification, document AI or language model recommendation | Compare error types, review effort and cost on labeled examples |
| Complex investigation | Human-led investigation with read-only assistance | Test whether information retrieval alone is adequate; adaptive agent only if justified |
| Approval, payment or bank-detail change | Existing authorized process | Explicitly outside prototype authority |

Causes are hypotheses, not findings. Use event logs and frontline feedback to distinguish missing information, policy issues and actual processing delays. Do not assume that reducing active handling time will reduce elapsed waiting by the same amount.

## 2. Scope gates before comparing

The following is a hypothetical review, not verified compliance. No real enterprise approval, access or data has been granted.

| Option | Sandbox disposition | Production disposition |
|---|---|---|
| Maintain current state | Comparator only | Existing risks still require review |
| A: process-only | Model using synthetic data | Pending owner and control approval |
| B: process improvement + deterministic routing | Simulate with synthetic data; no live ERP | Pending integration, data/security and control evidence |
| C: B + AI suggestions for ambiguous cases | Design offline comparison, no financial authority; no external data transfer | Pending AI assurance and all B gates |
| D: adaptive agent with financial action authority | Excluded from demo | Blocked as scoped: unauthorized financial actions |

A bounded read-only adaptive agent could be a different option later if evidence supports it. D is not excluded because all agents are inherently inappropriate; it is excluded because its proposed authority is incompatible with the case scope.

## 3. Illustrative hypothesis scoring

The following scores represent assumed comparative fit for a synthetic pilot, not actual gate passes or a verified shortlist. Production candidates cannot be formally ranked until applicable gates pass. In a real review, unknown ratings should remain U and unranked until evidence is available.

| Option | Value 30 | People 20 | Process 20 | Tech 15 | Governance 15 | Total /100 |
|---|---:|---:|---:|---:|---:|---:|
| Current state | 1 | 2 | 1 | 5 | 3 | 42 |
| A | 3 | 4 | 5 | 4 | 4 | 78 |
| B | 4 | 4 | 5 | 4 | 4 | 84 |
| C | 5 | 3 | 5 | 3 | 3 | 80 |
| D |: |: |: |: |: | Blocked |

Rationale: A addresses causes without introducing model operations. B adds consistent routing for known categories but depends on stable rules. C assumes additional value from interpreting ambiguous cases, yet carries review, evaluation and support overhead. These ratings are deliberately hypothetical, low-confidence and not benchmarked. Replacing value weight with 50% and using people 10%, process 15%, technology 15%, governance 10% produces A 73, B 83, C 86 and current state 38. The change in ranking shows why we need comparative evidence, not a predetermined AI recommendation.

## 4. Incremental value check

Original case assumptions: 2,000 exceptions/month, 20 minutes each, $60/hour. For a comparison at constant volume only, assume A reduces handling time to 16 minutes, B to 13 minutes, C to 12 minutes. These are untested scenario assumptions; prevention is intentionally excluded to isolate handling-time effects. Include human review effort in the measured time. Implementation and recurring costs below are illustrative planning estimates, not vendor quotes.

| Metric (USD where shown) | A | B | C |
|---|---:|---:|---:|
| Handling minutes | 16 | 13 | 12 |
| Annual released capacity hours | 1,600 | 2,800 | 3,200 |
| Annual gross capacity equivalent | $96,000 | $168,000 | $192,000 |
| One-time implementation | $20,000 | $50,000 | $80,000 |
| Annual recurring cost | $10,000 | $20,000 | $30,000 |
| Year-one net equivalent at 100% utilization | $66,000 | $98,000 | $82,000 |
| Year-one net equivalent at 50% utilization | $18,000 | $14,000 | −$14,000 |

Formula: annual released hours = 2,000 × (20 − new minutes) × 12 / 60. Annual gross capacity equivalent = hours × $60. Year-one net equivalent = gross × realization fraction − implementation − recurring cost. Assumes a full year at target, excludes ramp-up, tax, discounting, quality and risk impacts. Not cash savings. If prevention reduces residual volume, recompute final handling effort rather than adding overlapping benefits.

C versus B: 400 additional hours/year ($24,000 gross equivalent), $30,000 additional implementation, $10,000 additional recurring cost. At full realization, incremental year-one net equivalent is negative $16,000. This does not rule out C: quality, customer outcomes, control improvements or future scale may change the business case. It shows why an AI capability must earn its place on incremental evidence.

## 5. Proposed experiment and decision

Start with process discovery and compare A and B in a synthetic demonstration; test C offline only on residual ambiguous cases where a measurable gap persists. Do not claim that B meets the original 12-minute target: its assumption is 13 minutes. Confirm whether the additional minute is worth pursuing and whether quality or cycle-time effects justify an alternative.

| Test | Evidence to collect | Illustrative acceptance / stop condition |
|---|---|---|
| Process diagnosis | Validated variants, causes and ownership | Revisit if data cannot distinguish handling from waiting or causes remain unsupported |
| Rules vs standard work | Correct routing, effort, rework, overrides and elapsed time | Compare against baseline; no bypass of mandatory approval |
| AI vs rules on ambiguous subset | Held-out labeled sample, per-class recall, macro-F1, review time, false routing and cost | Macro-F1 ≥0.85 is a proposed minimum, not sufficient on its own; agree high-risk recall and review burden before pilot |
| Control and reliability | Unauthorized-action attempts, permission checks, duplicate actions, audit and fallback | Stop on any unauthorized action or mandatory control failure; investigate and retest |
| Adoption and benefit | Analyst feedback, actual effort, productive redeployment and downstream quality | Require owner and finance review before any production scale decision |

No pilot has been run. A future prototype will use reproducible synthetic data, not live invoices. Any real-world application would require representative authorized data, control testing, agreed sample sizes, approval and monitored rollout. A failed test is a learning outcome, not a reason to manipulate the criteria.
