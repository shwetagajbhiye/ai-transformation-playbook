# Applied people and change enablement: invoice exception management

**Illustrative scenario | Synthetic planning assumptions | No real workforce, testing or deployment**

Continues the [original case](01-invoice-exceptions.md), [technology comparison](02-invoice-technology-decision.md), [governance case](03-invoice-governance-operating-model.md) and [value case](04-invoice-value-realization.md). Option B is process improvement and deterministic routing in a local synthetic experiment. Option C adds offline AI suggestions for ambiguous cases. Neither authorizes live ERP access, supplier contact, master-data changes or financial actions. All role allocations and targets below are proposed, not approved.

## 1. Listen before redesigning

Possible barriers: analysts may rely on tacit knowledge to route unclear exceptions; procurement may receive incomplete handoffs; finance control owners may worry about bypassing approvals; managers may be concerned about workload redistribution; some analysts may fear job loss or increased monitoring. These are hypotheses, not reported employee opinions.

Proposed discovery: sample representatives across shifts and experience levels, observe authorized work or use synthetic walkthroughs, map informal handoffs and rework, identify accessibility requirements and capture concerns privately when appropriate. Ask what makes a case difficult, what a wrong route costs, which exceptions need context, and what would make the new workflow useful. Document suggestions and resulting design changes. Explain that capacity estimates are not a staffing decision.

## 2. Task and role design

| Task | Proposed future work | Human authority / fallback |
|---|---|---|
| Identify known exception categories | Approved deterministic classification in B | Analyst can correct; unknown cases stay in manual queue |
| Route known exceptions | Simulated assignment to correct queue | AP owner approves rules; analysts can escalate incorrect routing |
| Interpret ambiguous invoice text | Offline AI suggestion comparison in C | Analyst checks evidence, accepts or rejects within simulation |
| Resolve complex commercial dispute | Human-led investigation | Authorized AP/procurement colleagues decide under policy |
| Approve invoice or payment; change bank data | No change to existing authorized controls | Prototype has no action access; independent approval remains outside scope |
| Improve taxonomy and rules | Analyst feedback and process-owner review | Engineering implements versioned approved changes |

Role evolution hypothesis: analysts spend less effort on routine routing and more on complex cases, root-cause prevention and supplier-service work. Validate workload, skill requirements and authority before making role changes. No headcount reduction is assumed.

## 3. Learning and controlled experiment

A proposed synthetic exercise uses a small pilot cohort with a manual comparator and representative known, ambiguous, missing-data, misrouted, duplicate and prohibited-action scenarios. Actual cohort size and sample size must be set based on risk and expected variability. Protect learning time; no production permissions follow from completing this exercise.

- Analysts practice category correction, fallback and escalation, including deliberately wrong AI suggestions in the offline comparison.
- Managers learn how to interpret adoption versus performance, and how to avoid pressuring people into accepting unsafe suggestions.
- Process and control owners agree classification criteria and verify approval boundaries.
- Engineering demonstrates denied access, workflow outage and rollback using synthetic data.
- Change lead gathers feedback and records which design decisions changed.

Illustrative readiness criterion: all participants who will enter a future authorized pilot demonstrate required critical control tasks correctly; proposed routine scenario proficiency threshold 90%, with remediation and reassessment. Neither number is a validated benchmark. Set scoring rubrics and class-level acceptance thresholds before the experiment. An accessibility issue or unsafe fallback must be addressed before release.

## 4. Adoption and quality scorecard

The following is a **fabricated measurement example**, distinct from an actual pilot or the value case's financial projections.

| Metric | Synthetic counts | Calculated result | Interpretation |
|---|---|---|---|
| Readiness coverage | 8 of 10 affected users have access, practice and support | 80% | Investigate two missing users before any scale decision |
| Assessment coverage | 8 of 10 affected users assessed | 80% | Unassessed users are not automatically proficient |
| Proficiency among assessed | 7 of 8 meet proposed criteria | 87.5% | Seven of ten affected users have demonstrated proficiency; remediate gap |
| Eligible workflow adoption | 72 of 90 eligible synthetic cases; 10 additional out-of-scope cases excluded | 80% | Review 18 eligible manual cases; distinguish valid fallback from friction |
| Routing quality | 68 of 72 routed cases correct | 94.44% | Review all four errors by severity; not evidence of control safety |
| Feedback response | 6 of 8 issues due answered or resolved | 75% | Examine two outstanding issues; urgent issues follow incident rules |
| Mandatory controls | No observed unauthorized action in this fabricated example | Not a passed control test | Explicit negative tests and authorization review still needed |

Do not combine adoption and quality into a single success score. Record review and rework effort, matched case mix, workload, override reasons, critical errors and employee experience. The toy sample does not establish effectiveness or safety. Even perfect uptake would not authorize production. User feedback and task metrics should be aggregated appropriately; avoid individual productivity rankings.

## 5. Connect adoption to realized value without double counting

The v0.4 base case assumes 2,000 monthly exceptions, 20-minute baseline, 13-minute target for B, 62.5% effective first-year performance and 60% productive utilization of released capacity. At full annual performance, 2,800 hours are potentially released. After ramp-up, 1,750 hours are released; 1,050 are assumed productively used. Do not apply the illustrative 80% adoption rate again: the earlier performance ramp is an aggregate assumption, and these fabricated counts are not evidence for that model.

A proposed capacity plan for the 1,050 hours:

| Activity | Assumed annual hours | Outcome to verify | Owner |
|---|---:|---|---|
| Complex exception and backlog resolution | 500 | Backlog age, resolution quality and matched cycle time | AP process owner |
| Exception prevention and root-cause work | 350 | Recurrence rate for targeted categories | AP / procurement owners |
| Approved cross-training and capability development | 200 | Demonstrated proficiency and coverage | AP operations / change lead |
| Total | 1,050 | Evidence of actual activity and outcome | AP benefits owner |

The allocation is a planning hypothesis, not realized benefits. At $60/hour the total is $63,000 non-cash economic equivalent; first-year cost remains $70,000, so net economic equivalent is −$7,000 and assumed net cash impact −$70,000. Additional incremental learning, support or backfill expenditure, if any, must reduce the model's net value unless already included. Treat the 200 hours as productive only if approved and evidenced; if it is ordinary project training already costed, do not count it as redeployment. If only the 850 hours are confirmed, economic equivalent is $51,000 and net equivalent −$19,000 under unchanged costs. Do not add the value of backlog reduction or prevention again without checking overlap and the counterfactual. No monetary savings or employment changes are claimed.

## 6. Proposed decision and feedback loop

Review synthetic learning results with analysts, process owner, engineering and control owner. Address missing readiness, inspect four routing errors, rehearse fallback and verify prohibited actions are inaccessible. Evaluate C offline only if residual ambiguity remains; include review time and false acceptance of incorrect suggestions. Preserve decisions and feedback with owners and due dates. Any real pilot requires separately authorized data, release approval, workforce consultation as applicable, control testing and named incident responsibilities. Pause on mandatory control failure. Reassess benefits and costs before scale. If people cannot safely use the workflow or no credible productive use exists for released capacity, redesign or stop rather than force adoption.

Use the [People & Change Enablement Canvas](../templates/05-people-change-enablement-canvas.md). No exercises or interviews have actually occurred.
