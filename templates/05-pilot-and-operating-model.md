# Pilot and operating model brief

[Back to the Playbook README](../README.md) · [Back to Topic 4](../topic-04-design-pilot-and-operating-model.md)

## Completed example: P2P invoice exceptions

These are illustrative pilot commitments. Confirm actual dates, case volumes and spending limits before approving the test.

| Agreement | Example entry |
|---|---|
| Decision and scope | VP Finance approves a process-change test in one AP queue. Rules require a separate decision. AI, if justified, uses approved ambiguous cases offline. |
| Baseline and comparator | Compare process change with matched current handling. Compare rules with process-only performance. Compare AI assistance with current triage and any applicable rules on comparable ambiguous cases. |
| Success | Track rework and repeat handoffs for process change. Target 13 active minutes against the synthetic 20-minute baseline for the rules option, with routing quality at least as good as the comparator. Track overdue blocked invoices and review effort. |
| AI evidence | Use held-out cases with agreed reference routes. Use the [Topic 4 scorecard](../topic-04-design-pilot-and-operating-model.md#ai-evaluation-scorecard-a-passing-average-and-a-failed-release-gate) for the comparator, per-type counts, high-risk coverage, source support, deferrals and net review effort. Analysts confirm routes. |
| People and adoption | AP lead owns the queue and coaches analysts. Track eligible cases handled using the agreed workflow and ask analysts why they bypass it. |
| Control and fallback | Preserve payment and supplier-data authority. For a control breach, revert affected cases to manual review, reconcile open work, retain evidence and escalate to Finance Controls. Resume only after the delegated release owner approves with P2P and Finance Controls concurrence. |
| Spending authority | Record the separately approved pilot cap, spend to date and remaining commitment. The process-change rollout estimate is $20,000 setup plus $10,000 per year to run. |
| Review | P2P owner brings results and exceptions. Finance verifies economics and VP Finance decides whether to fund the next stage. |

## Blank copy

| Agreement | Fill in before launch |
|---|---|
| Hypothesis, decision and scope | Which decision will this test inform? Which people, cases, records and actions are in scope? |
| Dates, sample and budget | When will we start and review? How many cases by type do we need? What is the approved spending cap? |
| Comparator and evidence | What will we compare against and how will we account for case mix, analyst variation or prior exposure? |
| Work, training and adoption | What changes for each role? Who trains users and investigates bypasses? How will adoption be measured? |
| Approvals and exceptions | Who owns the queue, resolves exceptions, approves consequential actions, and can pause or restart? |
| Fallback and reconciliation | How do we return to manual work, reconcile open cases, preserve evidence and notify owners? |
| Pilot review | Who brings the evidence, who validates it, and who decides whether to proceed, redesign, or stop? |

| Metric or control | Baseline and period | Target or stop condition | Evidence source | Owner |
|---|---|---|---|---|
| Active time including review and rework | | | | |
| Routing quality and service | | | | |
| Adoption and support effort | | | | |
| AI per-type routing, source support, deferrals and net effort | | | | |
| Access, authority and traceability | | | | |
| Pilot and projected run costs | | | | |
