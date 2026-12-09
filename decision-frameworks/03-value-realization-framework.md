# Beyond ROI: Realizing Sustainable Enterprise Value

**Shweta Gajbhiye | Technology & Enterprise Transformation Leader**  
**Version 0.4 | Local working draft for author review | 5 December 2026**

*Value-led. People-centric. Process-driven. Technology-enabled. Governance-embedded.*

## My perspective

I believe value should be the starting point of every transformation initiative, not an outcome we attempt to justify after implementation.

Technology creates possibilities, but value is realized only when those possibilities translate into meaningful improvements in how an enterprise operates, serves its customers, empowers its people and manages risk.

Not every benefit needs to be financial, but every benefit should have a clear purpose, an accountable owner and a credible way of measuring progress.

For me, successful transformation is not measured by the number of applications deployed, processes automated or AI agents implemented. It is measured by the outcomes we achieve and our ability to sustain them.

The objective is not simply to deliver technology. It is to create capabilities that enable the enterprise to continuously deliver greater value.

## 1. Connect strategic intent to operational evidence

A useful value hypothesis is a testable chain: strategic objective → stakeholder problem → intervention → capability → changed behavior/process → measured outcome → sustained benefit. Specify the assumptions between each link. A released feature is an output; usage is an adoption signal; improved performance is an outcome. A benefit is the favorable outcome for an identified stakeholder, subject to evidence and attribution. These distinctions prevent a deployment metric from substituting for business success.

Example: a routing engine (output) is used by AP analysts (adoption), reduces active handling time without increasing rework (outcome), and enables backlog reduction or verified avoided expenditure (benefit). A change in handling time alone is not proof of cash savings.

| Dimension | Example measure | Evidence / caution |
|---|---|---|
| Financial | Incremental margin, actual spend reduction | Finance-approved comparator, ledger or contract evidence; use margin rather than gross revenue for net benefit |
| Operational | Throughput, active effort, elapsed time, defect rate | Comparable process populations and quality guardrails |
| Customer | Resolution time, satisfaction, retention | Cohort and response-bias checks; distinguish supplier and end customer |
| People | Workload, engagement, skill application | Voluntary feedback, workload/redeployment evidence; avoid invasive surveillance |
| Risk and governance | Control pass rate, incident severity, loss exposure | Control tests and risk-owner review; do not equate zero observed incidents with zero risk |
| Strategic | Time to enter a market, ability to scale | Evidence of capability use and alignment to a specific objective |
| Innovation | Validated hypotheses, reusable components | Learning and adoption, not experiment count alone; avoid counting downstream savings twice |

Categories overlap. Assign a unique benefit ID, record parent/child dependencies and use one primary reporting classification per benefit. Non-monetary outcomes remain visible alongside financial outcomes; avoid artificial monetary proxies.

## 2. Make the five leadership lenses operational

- Value-led: agree objectives, target, comparator, time horizon and acceptable downside before selecting technology.
- People-centric: identify beneficiaries, affected employees, accountable business owner, training and meaningful capacity use; include employee experience and workload guardrails.
- Process-driven: trace changes to end-to-end process outcomes; do not optimize one queue while increasing downstream rework.
- Technology-enabled: compare alternatives, incremental value, reliability and lifecycle costs, including model and integration changes.
- Governance-embedded: agree evidence, data permissions, finance validation, non-negotiable controls and decision authority. A favorable business case cannot waive mandatory controls.

## 3. Lifecycle, evidence and decisions

| Stage of transformation | Value work | Decision evidence |
|---|---|---|
| Discover | Define beneficiaries, outcome and owner | Material problem, strategic link and initial value hypothesis |
| Diagnose | Establish baseline, cost drivers, data quality and comparator | Representative measured baseline or explicit unresolved assumptions |
| Design | Compare options, model incremental benefits, costs, risks and disbenefits | Costed scenarios, benefit register, adoption and measurement plan |
| Validate | Test causal assumptions, controls, usability and unit economics | Representative experiment, effect uncertainty, guardrail performance |
| Deliver | Track adoption, operating costs and early outcomes | Release authorization, support, measurement and business ownership |
| Realize & Evolve | Verify attribution, actual cost and sustained benefits | Owner/finance validation, remediation or scale/retire decision |

The benefit itself can move from identified → projected → enabled → observed → validated → sustained. These are evidence states, not maturity scores. A failed control, changed assumptions or unreliable measurement may move a benefit back to an earlier state. No observed or validated status may be assigned to a synthetic illustration.

## 4. Establish the baseline and comparator

Define metric population, units, numerator/denominator, direction, source, owner, measurement period and exclusions. Separate active handling time from waiting time. Include manual review, failures and rework. Record distributions (e.g. median and 90th percentile elapsed time) where averages hide poor outcomes.

Compare with what would have occurred without the intervention, not necessarily last month's number. Use matched cohorts, phased rollout or randomized assignment where feasible and ethical; account for seasonality, case complexity, volume, policy and staffing changes. Document limitations when only before/after data are available. Track uncertainty with ranges and sample sizes rather than claiming causal precision without evidence. Freeze the approved baseline and version any changes with rationale; never silently reset it to meet a target.

## 5. Model benefits without conflating them

### Capacity and productive utilization

For a comparable case population, released hours = (counterfactual effort minutes − observed effort minutes) / 60. For stable volume N and time per case T, hours = N × (T_baseline − T_new)/60. If prevention reduces volume, use baseline expected volume × baseline time minus residual volume × new time; avoid adding overlapping savings from prevention and faster handling. Include exceptions, review, rework and new work caused by the intervention; align cost classification to avoid double counting.

Gross capacity equivalent = released hours × approved loaded hourly rate. Productively used capacity equivalent = gross equivalent × evidenced utilization fraction, assuming a common rate. Use role-specific rates if appropriate. Utilization is not adoption: a feature can be widely used without all freed time being redeployed. If no evidence of reuse exists, report the hours separately, with realized value unverified. Report negative effort changes as disbenefits, not zero.

Cash-releasing benefits require an actual attributable reduction in expenditure relative to an approved comparator, net of consequential costs. Avoided future spend requires an approved credible counterfactual (for example a planned hire or contract extension); classify it separately from realized cash reduction according to finance policy. Reallocated employee time is normally non-cash capacity, not a payroll reduction. Do not sum cash and capacity value for the same hours. Where a subset is monetized as cash, remove it from the separate non-cash capacity calculation.

### Costs and economics

Capture one-time discovery, design, development, integration, testing, training and transition; recurring licensing, infrastructure, inference, support, monitoring, evaluation, security, human review, change and retirement. Allocate shared costs transparently. Include disbenefits and downstream costs. Use consistent scope and avoid counting labor both inside measured handling time and again as incremental operating cost. Identify cash expenditure separately from allocated economic cost.

For comparable period P: net economic equivalent = validated incremental monetizable benefits (non-overlapping) − incremental economic costs. Net cash impact = verified incremental cash inflows and spend reductions − incremental cash outflows. Net capacity-equivalent value is a scenario measure, not accounting profit. ROI = (benefits − costs)/costs when costs > 0 and basis/time horizon are clearly stated. Distinguish economic ROI from cash ROI. Payback is the first period cumulative net cash flow becomes nonnegative after investment; do not call capacity-equivalent break-even cash payback. For multiyear cases, use finance-approved discount rate and dated net cash flows to calculate NPV = sum of CF_t/(1+r)^t for t=0..n; document inflation, residual value, taxes and exclusions as relevant.

Model ramp-up, adoption, performance, utilization, volumes, rate, recurring cost and downside scenarios independently when possible. Avoid multiplying adoption twice if observed handling already averages across adopters and non-adopters. Do not use optimistic estimates as realized outcomes. Show both cash and economic scenarios; report non-monetized benefits and risks alongside them.

## 6. Accountability and measurement

The business benefits owner is accountable for delivering and sustaining the outcome. The process owner is accountable for process performance and operational changes; these may be the same role. Finance validates monetary classification, cost basis, assumptions and evidenced spend impact under enterprise policy. Product/technology owners enable the capability, report performance and reliability, and own technical remediation. Change leads and frontline teams validate adoption and workload; control owners validate control effectiveness. Independent audit provides assurance according to its mandate, not day-to-day benefit approval.

Use the [Benefits Realization Canvas and Register](../templates/04-value-realization-canvas.md). For each benefit record owner, baseline, counterfactual, formula, target, observation, evidence quality, dependencies, disbenefits, cost IDs, overlap and decision status. Maintain a separate finance-approved cost register and reconcile at portfolio level. Keep evidence references in approved storage; avoid exporting sensitive employee or transaction information.

Proposed cadence: operational indicators weekly; benefit and cost reviews monthly; investment/scale review quarterly or at material change; immediate escalation on control failure. Adapt to enterprise delegations and risks. When a benefit is below target, distinguish adoption gaps, invalid assumptions, implementation issues, changed conditions or measurement errors. Record action, owner, due date and next decision. Do not hide negative outcomes. After handover, keep an accountable owner, operational budget, measurement cadence and sunset criteria. Stop, redesign or retire if continuing value does not justify cost or controls cannot be met.

## 7. Challenge the business case before scale

- Would the benefit happen anyway? What credible comparison supports attribution?
- Are we counting the same hours, revenue, or risk reduction across projects?
- Are new operating costs, adoption friction, human review and downstream effects included?
- Is the proposed savings cash, avoided spend, productive capacity or a non-monetary outcome?
- Has the business agreed what happens with released capacity? Are staff outcomes acceptable?
- What if the forecast is wrong? Which assumptions change the decision?
- Are mandatory controls demonstrably effective? Can the solution safely fall back?
- Who will keep measuring after the project team leaves?

Proceed to a bounded experiment when the hypothesis is material and testable; scale only after agreed evidence and control gates pass. Revisit the [Technology Decision Framework](01-technology-decision-framework.md) if an alternative provides better risk-adjusted value. Follow the [Governance & Operating Model Framework](02-governance-operating-model.md) for approval authorities and stop conditions.

## 8. Applied example and references

See [invoice value realization](../case-studies/04-invoice-value-realization.md) for a synthetic worked comparison, ramp-up and benefits register. This is an adaptable decision approach, not a validated enterprise standard or proof of actual career outcomes. Thresholds and categories need review with finance, business and risk teams.

Foundations: [PMI Benefits Realization Management Framework](https://www.pmi.org/learning/thought-leadership/series/benefits-realization/benefits-realization-management-framework), [PMI benefits ownership and accountability](https://www.pmi.org/learning/thought-leadership/series/benefits-realization/establishing-benefits-realization-ownership-accountability), and [UK Government Efficiency Framework](https://www.gov.uk/government/publications/the-government-efficiency-framework/the-government-efficiency-framework--2) (public-sector guidance used here for its conceptual distinction between cash and non-cash efficiency, not as corporate accounting policy). See [research rationale](../research/01-foundations.md). The integration and templates are proposed author-review material, not claims to originating established practices.
