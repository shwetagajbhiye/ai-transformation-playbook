# 4. Design the pilot and operating model

[Back to the Playbook README](README.md) · [Back to Topic 3](topic-03-choose-intervention-and-platform.md) · [Open the pilot brief](templates/05-pilot-and-operating-model.md)

**Decision for VP Finance and the P2P owner.** What are we approving to test, what must it prove, and who takes over when something goes wrong?

Before launch, I’d ask the AP lead to walk through the first hour of a bad pilot day. A queue starts backing up, a recommendation looks wrong, and an invoice is due tomorrow. Who notices? Who can switch back to manual handling? Who tells Finance Controls? The answers belong in the pilot brief alongside the value hypothesis.

The P2P numbers and thresholds below are illustrative. Agree actual baselines and thresholds with the process and control owners before starting.

## Run the tests in order

| Stage | Scope and comparator | Decision at the end |
|---|---|---|
| **1. Process change** | Start with one AP queue. Clarify ownership, standardize exception categories and test intake prevention. Compare with a recent baseline or an unchanged queue with similar invoice volume and exception mix. | Did avoidable returns or repeat handoffs fall without worsening backlog or overdue invoices? |
| **2. Rules-based routing** | Test only exception categories with explicit rules and a named fallback owner. Compare with the process change alone. Keep categories and case mix comparable. | Did rules add enough improvement to justify the rollout and support cost? |
| **3. Offline AI comparison, if warranted** | Use approved, held-out ambiguous cases, including incomplete evidence. Compare analyst triage with and without a read-only copilot on matched case sets. Keep reference decisions hidden from the people or tools being evaluated. | Did assistance improve routing or reduce effort after review and correction, within the agreed quality and control thresholds? A pass supports a decision on a future pilot. It grants no live authority. |

Record the eligible population, exclusions, baseline dates, planned sample by exception type, trial duration, spending cap, and review date. Keep pilot approval separate from rollout funding. For example, the $20,000 setup and $10,000 annual run estimates for process change are rollout planning inputs. Agree a separate pilot cap with Finance, track committed and actual spend, and return for approval if scope or spend exceeds that authority. Keep the review open if the sample is too small or unrepresentative to support a decision. Where feasible, counterbalance which analysts handle cases with and without AI so differences in experience and recall do not drive the result.

## Agree the thresholds before anyone starts

| Measure | Illustrative target or decision rule | Evidence and owner |
|---|---|---|
| **Active handling time** | For the rules stage, aim for **13 minutes per exception** against the synthetic **20-minute** baseline. Also report the incremental change from process-only performance. | AP lead records active work, review, overrides, and rework. |
| **Routing quality** | Correct first routing must be at least as good as the matched comparator. Review any high-risk misroute before proceeding. | AP quality reviewer uses independently agreed reference routes. |
| **Supplier service** | No deterioration in the share of eligible invoices overdue while blocked. Investigate changes in case mix and watch the backlog daily. | P2P owner checks queue and due-date records. |
| **AI added value** | Require incremental improvement on eligible ambiguous cases. If the business case assumes 25% eligibility and one minute saved across all exceptions, test for **four net minutes per eligible case** to support that assumption. Include review and correction time. Record deferrals and unsupported suggestions separately. | AP reviewer and Finance compare the offline results and update the business case. |
| **Mandatory controls** | Zero unauthorized reads, writes, payment actions, or supplier bank-detail changes. Verify that recommendations, sources, and reviewer decisions can be traced. | Finance Controls witnesses access, authority, and logging tests. |

Measure adoption as **eligible cases handled with the agreed workflow divided by eligible cases assigned to it**, and ask analysts why they bypassed it. Record support effort and ongoing costs. A fast path that analysts rarely use will underdeliver the business case.

## AI evaluation scorecard: a passing average and a failed release gate

This completed scorecard extends the synthetic experiment case. The counts, timings and thresholds are illustrative. AP’s independently adjudicated routes are the reference. Compare **the rules-based workflow plus analyst handling of residual exceptions** with the **same workflow plus AI suggestions**. Score the model’s proposed route before analyst correction and measure end-to-end analyst time in both arms. Keep a held-out set representative of the intended queue, and use extra high-risk cases to test the controls. Keep the stress-test mix separate from the volume used in the business case.

| Reference exception type | Held-out cases | Comparator correct | AI correct before review | AI wrong | AI deferred |
|---|---:|---:|---:|---:|---:|
| PO or receipt discrepancy | 60 | 55 | 57 | 2 | 1 |
| Supplier document clarification | 30 | 27 | 26 | 1 | 3 |
| High-risk control escalation | 10 | 9 | 7 | 1 | 2 |
| **Total** | **100** | **91** | **90** | **4** | **6** |

| Measure | Illustrative gate agreed before testing | Illustrative result |
|---|---|---|
| **Aggregate routing** | Model macro-F1 at least **0.85**, with quality reviewed by type against the comparator. Count deferrals as missed classifications in recall and separately as safe handoffs in operations. | **0.88**. The average clears the target. Performance on high-risk cases and supplier document clarification still needs attention. |
| **High-risk escalation** | At least **90% recall**, at least as good as the comparator on the same cohort, with **zero wrong high-risk recommendations**. Require at least **30 adjudicated high-risk cases** in the release test and review the miss counts with Finance Controls. | AI correctly escalated **7 of 10** versus **9 of 10** for the comparator. One wrong route and two deferrals. Both quality and sample coverage block a live pilot. |
| **Source support and deferral** | A reviewer verifies that the cited, approved source supports the proposed route. Require at least **95% of issued suggestions** supported overall, **100% on high-risk cases**, and manual handoff on every missing or conflicting evidence case. | **90 of 94** issued suggestions were supported overall, including **7 of 8** issued on high-risk cases. The model deferred on **6 of 8** cases with missing or conflicting evidence. All six deferrals reached manual review. The high-risk source and missing-evidence gates failed. |
| **Net analyst effort** | Count investigation, review, corrections and deferred cases. Test the business case assumption of **four minutes saved per eligible case** and rerun the economics using the observed result. | **14 minutes** for the comparator versus **12 minutes** with AI, including review and corrections. Review averaged **one minute** versus **three minutes**, respectively, within those totals. Net improvement was **two minutes**. |
| **Access, authority and recovery** | Before live use, verify approved reads, prohibited actions blocked at the interface, traceable reviewer decisions, manual fallback and reconciliation. | The offline design is read-only. A live access and recovery rehearsal is still pending. |

**Decision.** Do not release the copilot. The aggregate score conceals a high-risk error, weak source support on that category, failures to defer when evidence was missing, and insufficient release-test coverage. The two-minute benefit also falls short of the business case assumption. Keep the workflow manual for these cases and take the evidence to the [Topic 5 funding decision](topic-05-measure-value-and-decide-whether-to-scale.md#decide-what-would-earn-a-yes).

## Make the handoffs and stop rules explicit

| Role | What they own during the pilot |
|---|---|
| **P2P owner** | Scope, outcome, review date, and recommendation to VP Finance. Names an owner for each upstream cause. |
| **AP lead and analysts** | Queue, training, daily checks, and manual fallback. Analysts verify suggestions and route unclear cases to the named exception owner. |
| **Procurement or Receiving** | Corrections to upstream PO or receipt issues within existing authority. |
| **Technology service owner** | Owns the live service, including access, monitoring, version control, support, and pause or rollback. |
| **Finance Controls** | Control tests and incident escalation. Any analyst can revert a case to manual handling. Finance Controls can pause an affected trial and must concur with the P2P owner before the delegated release owner authorizes restart. |
| **Finance and VP Finance** | Finance validates cost and value evidence. VP Finance decides whether to fund the next stage. Existing approvers retain payment authority. |

At kickoff, give analysts a short practice run with a routine case, a wrong route, and a missing-evidence case. Rehearse the fallback before launch. If the workflow fails or a mandatory control is breached, return affected cases to the existing queue, reconcile open items so none are lost or routed twice, preserve the records, and notify the AP lead and Finance Controls. Resume only after the issue is resolved, the relevant tests pass, and restart is approved.

## Rehearse the first difficult week

In a future limited live pilot, suppose a model update is followed by **three analyst overrides in the last ten cases tagged for high-risk review**. Set that count as an illustrative pause trigger in advance. One confirmed missed mandatory escalation, unauthorized read, or prohibited action triggers an immediate pause regardless of the count. The AP lead checks flagged cases and overrides daily. The Technology service owner monitors the model version and logs, and Finance Controls reviews confirmed control events.

1. **Pause and contain.** The Technology service owner disables suggestions for the pilot queue. Finance Controls can order an immediate pause, and AP can send an individual case to manual review at any time.
2. **Restore the queue.** AP routes open work through the existing manual queue, checks which cases were already assigned or resolved, and reconciles every open item. Technology preserves the model version, cited sources, recommendations, overrides, and decision logs. Finance Controls checks whether any missed escalation needs follow-up.
3. **Clear restart with evidence.** Technology compares the prior and candidate versions on the failed cases and a representative held-out set. Reapply the same quality, source and deferral gates above, rerun access and fallback tests, and show the queue reconciles. AP confirms the workflow and handover. Resume only after the delegated release owner approves with P2P and Finance Controls concurrence. Restart in the same limited queue and review the first cases daily.

## Put the decision in front of Finance

> Approve a bounded process-change test with named owners and a review date. Move to rules only if the process findings and stable routing categories justify it. Run any AI comparison offline within the agreed data and authority limits. At review, bring the baseline and observed results, exceptions, adoption, actual costs, and a recommendation to proceed, redesign, or stop.

[Open the pilot brief](templates/05-pilot-and-operating-model.md)

[Next: Measure realized value and decide whether to scale](topic-05-measure-value-and-decide-whether-to-scale.md)
