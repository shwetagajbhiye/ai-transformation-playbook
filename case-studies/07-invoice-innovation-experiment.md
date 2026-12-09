# Applied innovation and experimentation: invoice exception management
**Illustrative experiment design and fabricated result examples | No enterprise test performed**

I would challenge whether AI is needed for residual invoice ambiguity, rather than start with an agent prototype. This continues the [technology case](02-invoice-technology-decision.md), [governance case](03-invoice-governance-operating-model.md), [value case](04-invoice-value-realization.md), [people case](05-invoice-people-change.md) and [process case](06-invoice-process-intelligence.md).

## 1. Sequence the experiments

| ID | Hypothesis | Smallest useful test | Decision |
|---|---|---|---|
| E1 | Clear taxonomy and ownership reduce unnecessary handoffs | Co-design standard work, inspect toy cases and design a matched future pilot | Establish process baseline |
| E2 | Deterministic routing reduces active effort without worsening quality | Simulated rules and labeled synthetic scenarios; future authorized comparison against A | B candidate, not production approval |
| E3 | AI suggestions add value for ambiguous cases beyond B | Offline comparison on a held-out, approved labeled dataset; no live calls in this content package | Evaluate incremental quality and review burden |
| E4 | An agent needs authority to execute financial actions | No experiment with live authority; hypothesis unsupported and prohibited in scope | Stop / exclude |

The toy process log is not a held-out AI evaluation dataset. It cannot support a conclusion about AI accuracy or measured efficiency. Keep analysis, evaluation and production environments separate.

## 2. Illustrative E3 decision design

Proposed primary criterion: macro-F1 at least 0.85 on representative labeled ambiguous cases, together with independently agreed class-level recall, false routing, review effort, cost and human factors. This is a proposed threshold from the earlier case, not an industry benchmark. Define acceptable critical error counts and minimum denominators before testing. Zero observed prohibited actions in a toy dataset does not prove safety. No payments, ERP writes, supplier communications or bank-detail changes; authority must be absent at interface. AP process owner, technology and control owners review evidence.

The following outcomes are fabricated to illustrate how a leader could interpret a test; no model was executed.

| Evidence | Hypothetical observation | Decision implication |
|---|---|---|
| Macro-F1 | 0.88 | Proposed aggregate threshold met; not sufficient |
| High-risk category recall | 7/10 (70%) | One wrong route and two deferrals. Blocks live approval under the proposed high-risk gate |
| Mean review time | 3 minutes per case vs hypothetical 1 minute for B | Review is included in the synthetic totals of 12 minutes with AI and 14 minutes for the comparator |
| Control authority | No financial tools included in planned sandbox | Design intent only; independent verification required |
| User proficiency | Not assessed | No pilot readiness evidence |

The [completed scorecard in Topic 4](../topic-04-design-pilot-and-operating-model.md#ai-evaluation-scorecard-a-passing-average-and-a-failed-release-gate) adds the per-type counts, source checks and release gates. End the current trial at the review. Iterate offline only if meaningful residual demand and a bounded learning plan are confirmed. Do not move to production. If the additional review effort outweighs improvements, pivot to better taxonomy or stop AI exploration. Avoid lowering thresholds simply because a prototype is appealing.

### How the worked scorecard was calculated

Each row is the AP reference route. Columns are the model’s suggestions before analyst correction, plus deferral. The counts below are fabricated for the worked example.

| Reference route | PO or receipt discrepancy | Supplier document clarification | High-risk control escalation | Deferred |
|---|---:|---:|---:|---:|
| PO or receipt discrepancy | 57 | 1 | 1 | 1 |
| Supplier document clarification | 1 | 26 | 0 | 3 |
| High-risk control escalation | 0 | 1 | 7 | 2 |

For each class, divide twice the correct count by the sum of actual and predicted class counts. The three class F1 scores are approximately 0.966, 0.897 and 0.778. Their unweighted mean is 0.880. Deferred cases remain in the reference denominator and are also checked for safe manual handoff. Source support is audited separately on the 94 issued suggestions.

## 3. Economics of incremental innovation

At unchanged monthly volume and full annual performance, B assumes 13 minutes, C 12 minutes. C releases 400 incremental hours/year versus B (2,000 × 1 × 12 / 60), equivalent to $24,000 gross capacity at $60/hour. C adds $30,000 implementation and $10,000 annual operating cost versus B, or $40,000 incremental first-year cost. Even at full utilization and performance, the incremental first-year net capacity equivalent is −$16,000. This is a scenario comparison, not cash savings; actual residual-case volume, review effort and support costs may change it. Do not add separate quality or risk values unless independently supported and non-overlapping. The v0.4 ramp model remains a separate B planning case.

## 4. Industrialization checklist

If a future experiment supports an investment, validate business ownership, approved representative data, access controls, architecture and integration, fallback, human review and proficiency, monitoring, incident response, benefits register, independent control evidence and release authority. A scale decision must document the approved next scope and rollback. Publish learnings including failed hypotheses; no actual pilot, employee study or AI evaluation has occurred.

Use the [Experiment Canvas](../templates/07-innovation-experiment-canvas.md).
