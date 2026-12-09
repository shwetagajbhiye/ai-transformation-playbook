# 5. Measure realized value and decide whether to scale

[Back to the Playbook README](README.md) · [Back to Topic 4](topic-04-design-pilot-and-operating-model.md) · [Open the value review worksheet](templates/08-value-review-and-scale-decision.md)

**Decision for VP Finance and the P2P owner.** Which change should we expand, which needs another test, and which should we stop funding?

I’d ask the AP lead to bring the queue and handling records, the P2P owner to show where freed time went, Technology to explain what it costs to run, and Finance Controls to report whether the agreed controls held. Keep each stage separate. A good result for rules-based routing gives us a stronger comparator for AI.

## Compare the forecast and the observed results

Freeze the pilot scope and comparator from the brief. Compare the same exception types, count review and rework in both groups, and show results for eligible cases that bypassed the new workflow. Use comparable reporting periods and account for changes in volume, case mix and adoption before attributing a difference to the intervention. If the groups differ materially, show the breakdown and record what needs a better test.

The numbers below are **synthetic pilot results**. They illustrate how I’d present the review to Finance.

| Question | Agreed comparison | Illustrative result |
|---|---|---|
| Did rules make handling faster? | Compare with the process-only workflow at 16 active minutes per exception. The original 20-minute baseline measures the combined change. | Rules averaged 13 minutes over 400 comparable exceptions. The incremental gain was 3 minutes per case, or **20 hours freed** during the pilot. |
| Did quality and service hold? | Correct first routing should hold or improve. The share of overdue blocked invoices should stay stable or fall. | Correct first routing was 94% in both groups. Overdue blocked invoices were 4% in both groups. Review the underlying counts and high-risk cases before treating these rates as stable at scale. |
| Where did the capacity go? | The AP lead identifies work completed with the freed time. Finance verifies any spend reduction separately. | AP logs support **12 hours redeployed** to aged invoices. The remaining eight hours have no documented use. Finance verifies **$0 cash savings**. |
| What did AI add? | Offline, compare AI-assisted review with existing triage for comparable ambiguous cases. The business case assumed **four net minutes saved per eligible case**. | The offline comparison saved **two net minutes per eligible case**, including corrections. The modeled time benefit needs to be revised. |
| Did mandatory controls hold? | Test access, authority, traceability and fallback within the approved scope. | Assume no breaches and passing checks within the tested rules-pilot scope. Live AI access and recovery tests are still pending. |

## Rebuild the scale case from the pilot

Separate **hours freed**, **verified redeployment**, and **verified cash savings**. For the rules pilot, 12 documented hours at the illustrative loaded rate of $60/hour give $720 of non-cash capacity value for the pilot period. If the synthetic ledger shows $1,200 of incremental pilot cost, the pilot’s net economic result is −$480. If all $1,200 was paid in cash with no reduction in spend, its net cash impact is −$1,200. Track those results separately from the rollout forecast. Leave pilot net value open if spending or redeployment evidence is incomplete.

For a broader rollout, use expected eligible volume, actual workflow adoption, measured review and rework, and a realistic ramp. Use current integration, training, support and monitoring estimates. Carry forward the ongoing cost of model usage and evaluation for AI. Check that adoption and ramp assumptions do not count the same effect twice.

In the AI example, **two minutes saved on 25% of exceptions gives half a minute across all exceptions**. Holding the Topic 2 assumptions fixed, that halves the projected incremental first-year time value from $9,000 to $4,500. Against $40,000 incremental cost, the revised shortfall is **$35,500**. This is a projection informed by the offline test. Any additional benefit from fewer misroutes or overdue invoices needs separate evidence before Finance counts it.

## Decide what would earn a yes

Carry forward the [Topic 4 AI scorecard](topic-04-design-pilot-and-operating-model.md#ai-evaluation-scorecard-a-passing-average-and-a-failed-release-gate) as a release record. Macro-F1 **0.88** cleared the **0.85** target. High-risk escalation was **7/10** versus **9/10** for the comparator, with one wrong route and two deferrals. Source support on high-risk cases was **7/8**. The AI deferred on **6/8** cases with missing or conflicting evidence. All six deferrals reached manual review. Analyst time fell from **14 to 12 minutes**, including review and corrections. Only ten high-risk cases were tested, below the planned minimum of 30. **End this trial at the review. The economics and the high-risk release gates both fail.**

A future proposal would need to pass three gates before VP Finance funds live use:

| Gate | What would earn approval for the next stage |
|---|---|
| **Economics** | At two minutes saved, reduce incremental first-year cost from **$40,000 to $4,500 or less**, verify **$35,500** in separate first-year benefit at the current cost, or close the gap through a combination. For example, **$25,000** in revised costs and **$21,000** in independently verified additional benefit yield **$500** in net economic value with the **$4,500** capacity estimate. Finance checks that the benefits are realizable, distinct and support its funding criteria. Cash impact still needs its own evidence. |
| **Quality** | Rerun the same scorecard against the same workflow comparator. Demonstrate macro-F1 of at least **0.85**, high-risk recall of at least **90%** and at least as good as the comparator on **30 or more** adjudicated high-risk cases, and zero wrong high-risk recommendations. Verify source support on at least **95%** of suggestions overall and **100%** on high-risk cases, and confirm manual handoff for all cases with missing or conflicting evidence. Re-estimate value using measured net effort. |
| **Controls and ownership** | Finance Controls and the Technology service owner verify read-only access, traceability, blocked payment and master-data actions, and a successful pause, manual fallback, and reconciliation rehearsal. The named P2P owner accepts the process outcome, AP owns the queue, and Technology accepts ongoing monitoring, support and rollback. The delegated release owner signs off after the required control and data approvals. |

**What a yes would authorize.** Subject to those gates, approve **one AP queue, two weeks, up to 100 eligible exceptions, and a separate $2,000 pilot spending cap**, with VP Finance review on **business day 10 after launch**. These are illustrative approval terms. The tool can read approved records and suggest a route with evidence. Analysts retain routing and approvals. Posting, payment release and supplier bank-detail changes remain outside scope. Record the pilot cap and any pilot expense in the investment view once, whether it is included in setup or tracked separately. Use Topic 4’s pause and restart rules. At the review, assess the same measures on the live queue and decide whether to stop, extend within an approved scope, or return for a separate expansion decision.

## Ask for a decision by intervention

| Decision | Evidence required |
|---|---|
| **Scale** | Results meet the agreed outcome and control thresholds. The updated economics support rollout at expected adoption. A named operating owner accepts the handover and agrees when to review value again. |
| **Redesign and retest** | A credible benefit remains and a specific issue can be tested. Set a spending cap, an owner, and a deadline for the next decision. |
| **Stop** | The evidence shows insufficient value or an unmet control that the team cannot resolve. For a mandatory control failure, pause affected work and follow the pilot’s escalation and fallback procedure. |

> **P2P recommendation.** Continue the process change in the pilot queue. Hold expansion of rules until Finance confirms the rollout economics and AP can show sustained redeployment. End the current AI trial at its agreed review point. Revisit it if a narrower scope, lower cost, or separately evidenced quality benefit can change the decision.

Record the scope approved, evidence, funding conditions, accountable owner, and review date. At the next review, ask whether the benefit is still visible in queue performance, operating workload, and Finance records.

[Open the value review worksheet](templates/08-value-review-and-scale-decision.md)

[Return to the Playbook README](README.md)
