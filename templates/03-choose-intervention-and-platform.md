# Intervention and platform decision worksheet

[Back to the Playbook README](../README.md) · [Back to Topic 3](../topic-03-choose-intervention-and-platform.md)

**Use this guide with the process owner, technology lead and control owner.** Bring the baseline and business case.

| Intervention | Fits when | Evidence to ask for |
|---|---|---|
| Process redesign | Upstream defects, unclear ownership or unnecessary handoffs create the work | Fewer avoidable exceptions or less rework after changing the process |
| Rules-based automation | Inputs and decisions are stable, explicit and testable | Correct routing across expected cases, exceptions and fallback paths |
| Copilot | Inputs are ambiguous and a person needs help interpreting or drafting | Better speed or quality with human review, including corrections and review effort |
| Agent | The workflow genuinely needs multi-step action and can be bounded | Reliable completion, authorization and escalation tests, auditability and safe failure |

Keep the current process as the comparator. Compare each viable option on incremental value, total cost, workload, quality and control evidence. Record which assumptions could reverse the choice.

| Derive platform criteria from | Write a testable requirement |
|---|---|
| Workflow | Which systems, inputs, handoffs and response times must it support? |
| Business case | What are the implementation, usage, integration and support cost ceilings? How will cost change with volume? |
| Controls | What access restrictions, approvals, audit logs, data handling and recovery capabilities must it demonstrate? |
| Operations | Who can maintain it, monitor failures, change rules and move the workflow or its data if needed? |

## Completed example: P2P invoice exceptions

| Decision field | Example entry |
|---|---|
| First change and owner | P2P owner tests clear exception ownership and intake prevention with AP and Procurement. |
| Comparator | Use current triage for the process test. Use the process-plus-rules workflow as the comparator for incremental AI value where rules apply. |
| AI scope | Offline routing suggestions for ambiguous cases, with source evidence, deferral and analyst confirmation. |
| Mandatory gates | Approved data access, traceable reviewer decisions, and zero posting, payment, or supplier bank-detail authority. Finance Controls checks each gate. |
| Economic question | With a synthetic $31,000 first-year incremental shortfall, what measurable improvement or cost reduction would change the decision? |
| Approval requested | Fund a bounded process test. Scope an offline AI comparison only if eligible cases and evidence support it. |

## Blank decision record

| Field | Record before approving the pilot |
|---|---|
| Process step and evidence | Which task needs to change? What did discovery show? |
| Chosen intervention and comparator | What will we test, against what, and why? |
| Existing capability and platform gap | What can the current system do? Which gap justifies evaluating another option? |
| Demo acceptance criteria | Which cases, metrics and thresholds will every candidate face? |
| Mandatory controls and fallback | What must pass? Who verifies it and who can stop the test? |
| Economics and ownership | What is the cost ceiling? Who owns support, benefits and delivery risk? |
| Decision and review date | What is approved now? Which evidence and named owners are required at the next review? |
