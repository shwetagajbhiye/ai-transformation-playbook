# Process discovery worksheet

[Back to the Playbook README](../README.md) · [Back to Topic 1](../topic-01-find-process-value.md)

Complete this with the process owner and the people who do the work. Label figures **observed**, **estimated**, or **unknown**. Record a source and owner for each baseline measure.

## Completed example: P2P invoice exceptions

The figures are synthetic planning assumptions.

| Field | Example entry |
|---|---|
| Scope and owner | Invoice receipt to authorized posting. Trace upstream PO and receipt causes. P2P owner leads, AP lead owns triage, Procurement or Receiving owns upstream corrections, and Finance Controls confirms guardrails. |
| Three cases | Clean match follows the normal route. Missing PO sends an invoice back for correction. A stalled invoice is traced to separate approval wait from time spent interpreting evidence to determine ownership. |
| Baseline | 10,000 invoices per month × 20% with exceptions = 2,000 affected invoices. At 20 active minutes per invoice, about 667 hours per month. At a synthetic $60/hour, the baseline represents $40,000/month of labor capacity. Verify counts in invoice and queue records and active minutes through observation. |
| Unknowns | Volume and active minutes by cause, repeat touches, elapsed time distribution, overdue blocked invoices, and reviewer agreement on ambiguous cases. |
| First options to investigate | Test an intake check for missing fields and escalation or delegation for approval waits. Preserve existing approvals and payment authority. |
| AI hypothesis | On ambiguous cases, an AI routing suggestion with source evidence improves correct first routing or reduces total handling time compared with existing triage and any applicable rules. The analyst confirms the route. |
| Evidence and stop conditions | Have AP reviewers adjudicate the same sample independently. Include ambiguous cases with incomplete evidence. Measure accuracy, review effort, repeat handoffs, and unsupported suggestions. Pause for control failures. |
| Decision requested | Approve bounded discovery. P2P owner returns to VP Finance in two weeks with a verified baseline by cause and a recommendation for the first test. |

## Blank copy

| Field | Fill in with your team |
|---|---|
| Decision and sponsor | What decision do you need, from whom, and by when? |
| Trigger → outcome | What starts and ends the scoped process? What upstream or downstream effects matter? |
| Owner and handoffs | Who owns the outcome, performs the work, corrects exceptions, and approves decisions? |
| Three case traces | Record a straightforward case, a reworked case, and a stalled case. Capture inputs, actions, evidence consulted, next owners, active minutes, and waiting time. |
| Root-cause hypotheses | Where might the exception originate? What evidence could confirm or rule out each cause? |
| AI hypothesis | What judgment-heavy task could AI assist? What should it suggest, what will a human verify, and how will you compare it with current triage or a rule? |
| Guardrails and evidence gaps | What authorities stay in place? Which records are permitted? What evidence is missing, who will obtain it, and what would stop the test? |
| Recommendation and review date | What should the sponsor approve now? Who will bring back the evidence, and when? |

| Baseline measure | Definition and unit | Period and population | Value and confidence | Source and owner |
|---|---|---|---|---|
| Transaction volume and exception rate | | | | |
| Active effort, loaded hourly rate and rework | | | | |
| Elapsed time and waiting by handoff | | | | |
| Service impact and quality | | | | |
| Control exceptions | | | | |
