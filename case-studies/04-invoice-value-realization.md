# Applied value realization: invoice exception management

**Illustrative scenario | Synthetic assumptions only | No actual deployment, measured benefits or approvals**

Continues the [original case](01-invoice-exceptions.md), [technology decision](02-invoice-technology-decision.md) and [governance model](03-invoice-governance-operating-model.md). Option B (process improvement + deterministic routing) is a candidate for a bounded experiment. Option C adds AI suggestions offline for residual ambiguous cases only. No payment, ERP write or supplier contact authority is granted.

## Start here for a decision meeting

**Decision for the accounts payable (AP) process owner and sponsor.** Which improvement should we test first, and what evidence would justify the next investment?

| Principle | How I apply it to this P2P decision |
|---|---|
| **Value-led** | Compare the cost of each option against released handling capacity, supplier service and control quality. Ask Finance to validate any proposed cash benefit. |
| **People-centric** | Have AP analysts map common exceptions and test the new workflow. Give the AP owner responsibility for how released time is used and monitor analyst workload. |
| **Process-driven** | Trace exceptions from purchase order and invoice receipt through matching, investigation and approval. Check which problems upstream teams can prevent before redesigning the queue. |
| **Technology-enabled** | Start with clearer categories and ownership. Test deterministic routing for known cases, then evaluate AI suggestions offline for cases that remain ambiguous. |
| **Governance-embedded** | Keep human review for ambiguous cases and retain existing payment and supplier-data authority. Pause the pilot and escalate to the finance control owner if a mandatory control fails. |

Use the [first-year value calculator](../templates/04-first-year-value-calculator.md) to reproduce the scenarios and change the assumptions. In the base case, adding deterministic routing releases **1,750 hours in year one**, of which **1,050 hours** are assumed to be used productively. The net economic value estimate is **−$7,000**, and the modeled cash impact is **−$70,000**. These figures support testing a lower-cost process improvement first and requiring evidence before approving the next investment.

## 1. Value hypothesis and baseline

Simplifying categories and ownership and routing known exceptions may reduce investigation effort and rework, allowing analysts to focus on unresolved complex cases, improving service without weakening financial controls. Causes and benefits are hypotheses. Initial planning assumptions are 10,000 invoices/month, 20% exceptions, 2,000 exceptions/month, 20 active minutes/exception, median elapsed time 48 hours, $60/hour loaded cost. Original aspirations are 12 active minutes and 36 elapsed hours; Option B assumes 13 active minutes, not achievement of the 12-minute aspiration. Actual baseline remains unmeasured.

## 2. Benefit and guardrail register

| ID | Outcome / classification | Baseline → proposed target | Owner / evidence | Status |
|---|---|---|---|---|
| B01 | Handling capacity, non-cash economic | 20 → 13 min; 2,800 annual hours potential at constant volume | AP owner / active time including review and rework, matched case mix | Projected only |
| B02 | Productive redeployment, realization of B01 (not additive) | Unknown → 60% planning scenario | AP owner / approved capacity plan, backlog/work records and workload feedback | Hypothesis |
| B03 | Supplier service, non-monetary | Median 48 → 36 hours aspiration; P90 to establish | AP owner / event log resolution times, comparable cases | Projected target only |
| B04 | Analyst experience, non-monetary | Unknown → agree target before pilot | AP operations / voluntary feedback, workload and training | Identified |
| B05 | Cash reduction | No approved spend-reduction plan | Finance / budget and actual spend evidence versus comparator | Not evidenced; modeled zero |
| G01 | No unauthorized financial action | Zero tolerated | Finance control owner / authorization tests, audit trail and incident review | Mandatory gate, untested |
| G02 | Routing/rework quality | Unknown; agree class-level thresholds | AP owner / labeled sample, overrides and downstream rework | Guardrail, untested |

## 3. Consistent full-year option comparison

| Metric | A: process | B: process + automation | C: B + AI |
|---|---:|---:|---:|
| Minutes / exception | 16 | 13 | 12 |
| Released hours / year | 1,600 | 2,800 | 3,200 |
| Gross capacity equivalent | $96,000 | $168,000 | $192,000 |
| One-time cost | $20,000 | $50,000 | $80,000 |
| Annual recurring cost | $10,000 | $20,000 | $30,000 |
| Net equivalent at 100% utilization | $66,000 | $98,000 | $82,000 |
| Net equivalent at 50% utilization | $18,000 | $14,000 | −$14,000 |

No ramp-up or prevention modeled in this comparison; costs as previously assumed. Net equivalents are not actual cash savings. At 50% utilization A marginally outperforms B, so the decision depends on productive redeployment and incremental evidence. C adds 400 hours/year ($24,000 gross) versus B but costs $40,000 more in year one, so its incremental year-one net equivalent at full utilization is -$16,000. Quality or service improvements may justify further testing, not assumed benefits.

## 4. Year-one ramp and utilization sensitivity for B

Assume no improvement in months 1–3, half target improvement in months 4–6, full target improvement in months 7–12. This is an effective 7.5 full-performance months, or 62.5% of annual potential. Apply utilization separately to the hours actually released. Assume full $50,000 implementation and $20,000 recurring costs incurred in year one; conservatively treat both as cash outflows for this scenario only, with no verified cash reduction. Rate $60/hour, no other cash effects. Do not multiply adoption again: effective performance already reflects the combined implementation ramp. No actual observed data.

| Year-one metric | Downside 30% utilization | Base 60% | Upside 90% |
|---|---:|---:|---:|
| Released hours after ramp | 1,750 | 1,750 | 1,750 |
| Productively used hours | 525 | 1,050 | 1,575 |
| Gross potential capacity equivalent | $105,000 | $105,000 | $105,000 |
| Productively used equivalent | $31,500 | $63,000 | $94,500 |
| Total assumed cost | $70,000 | $70,000 | $70,000 |
| Net economic equivalent | −$38,500 | −$7,000 | $24,500 |
| Net cash impact | −$70,000 | −$70,000 | −$70,000 |

Break-even productive utilization after ramp = $70,000 ÷ $105,000 = 66.67%. Without ramp = $70,000 ÷ $168,000 = 41.67%. Base year-one economic ROI = −$7,000 ÷ $70,000 = −10%, not cash ROI. Year-two steady-state base at 60% = $100,800 used equivalent − $20,000 recurring = $80,800 net economic equivalent, if performance and utilization persist; no new implementation cost assumed. Cash impact remains negative $20,000 for year two absent cash benefits. Do not report cash payback from these figures.

## 5. Test the decision, not the spreadsheet

If prevention later reduces exceptions to 1,800/month while active handling falls to 13 minutes, compare 2,000 × 20 versus 1,800 × 13 minutes per month. Annual released effort = 3,320 hours, versus 2,800 at unchanged exception volume. Do not also add the full standalone prevention benefit: that would double-count the interaction. This illustrative sensitivity is separate from the preceding ramp model.

Proposed measurement: gather authorized baseline across comparable invoice types, measure active handling inclusive of review, track elapsed resolution median and P90, false routing, overrides, rework and adoption; use matched cohorts or phased rollout with case mix controls. Agree sample size, targets and stop rules before testing. For capacity realization, document how analysts use released time for complex cases or backlog and validate evidence with AP and finance. If capacity cannot be used productively, keep the hours as operational evidence rather than claim financial value. Any actual spend reduction must be approved and evidenced, and removed from the corresponding non-cash capacity total.

## 6. Decision and operating review

With base ramp and utilization assumptions, B does not break even economically in year one. It could still be justified by sustainable later-year benefits, service or quality gains, but those require evidence and an agreed horizon. A lower-cost process-only test remains a credible alternative. Do not approve production based on this model. AP owner and finance review monthly; control failures require immediate pause and escalation; delegated investment authority decides whether to scale after evidence and gate review. Use the [Value Realization Canvas](../templates/04-value-realization-canvas.md) and [Governance Canvas](../templates/03-governance-operating-model-canvas.md). No test or realization has occurred.
