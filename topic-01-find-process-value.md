# 1. Find value in an end-to-end process

[Back to the Playbook README](README.md) · [Open the discovery worksheet](templates/01-find-process-value.md)

**Decision for VP Finance.** Which source of invoice exceptions is worth investigating first, who owns it, and what evidence would justify a change?

When an invoice queue is slow, I’d ask the P2P owner to trace a few invoices with the people who handled them. A queue can look like an accounts payable (AP) problem even when the cause sits with purchasing, receiving, or the business approver. I want to know which work can disappear, which work can move faster, and which decisions still need a person. The examples and figures below are synthetic.

## Agree where to look

Map the full flow: **requisition → purchase order → receipt → invoice → match and resolve → post and pay**. Measure invoice receipt to authorized posting. Trace back to the PO and receipt whenever they explain an exception. Use the due date to identify supplier impact, and keep payment execution outside the proposed change.

I’d ask the P2P owner to bring an AP analyst, whoever owns PO or receipt corrections, a business approver, the Finance controls lead, and someone who can pull the data. Bring invoice timestamps, PO and receipt status, queue history, and due dates. If the system only records when work moves between queues, observe a sample to estimate active handling time.

## Follow three invoices with the people who handled them

At each step, ask the person to show the record or screen they used. **What did you know at the time? What did you look up? Who could act? What happened next?** Separate time spent working from time spent waiting. Use these first traces to form hypotheses, then check the frequency and effort in a wider sample.

| Invoice to trace | What I’d look for | What I’d test |
|---|---|---|
| **Straightforward match** | Where the PO, receipt, and invoice agree, which checks and handoffs already work? | Use the clean path as a comparator and keep it out of the exception pilot. |
| **Returned for correction** | A missing PO reference sends the invoice back. Was the PO available when the invoice arrived? Did the supplier know what to include? | Test an intake validation rule or supplier guidance once procurement verifies the cause. |
| **Stalled in the queue** | Was it ready for an unavailable approver? Or was AP reading supplier emails, invoice notes, and policy to work out who should act? | For approval waits, check delegation and escalation. For ambiguous routing, test AI suggestions with supporting evidence and analyst review. |

## Put a number on the problem Finance might fund

**10,000 invoices per month × 20% with exceptions = 2,000 invoices requiring handling. At 20 active minutes each, that’s about 667 hours per month.** At the illustrative $60 loaded hourly rate, that is **$40,000 a month in labor capacity**, or **$20 per affected invoice** before any change. Use that as a baseline for sizing the opportunity. Ask Finance to validate the rate and AP to break the effort down by cause before forecasting what can be removed or redeployed.

| VP Finance question | Evidence I’d bring |
|---|---|
| **Where is the work?** | Volume and active effort by cause. Count an invoice once in the exception rate. Track repeat touches separately and include their effort in the handling time. |
| **Where is the supplier impact?** | Median and 90th-percentile receipt-to-posting time and invoices due soon or overdue while blocked. Distinguish waiting for a receipt, supplier response, or approval. |
| **What could go wrong?** | Incorrect routing, rework, and existing control requirements. Keep match tolerances, payment authority, and supplier bank-detail changes out of the proposed trial. |
| **How reliable are these numbers?** | The period, population, data source, and owner of each metric. Check duplicate events, missing timestamps, and open invoices. Label system measures, sample estimates, and unknowns. |

## Test AI where the evidence supports it

I’d start with one task: **suggest the right owner for an ambiguous exception and show the source that supports the suggestion**. Ask two AP reviewers to route the same set of cases independently using approved records. Where they disagree, find out whether ownership is unclear or the evidence is incomplete. Resolve those issues before treating the cases as a reliable benchmark.

Compare current triage, any workable rules, and AI-assisted review on the same cases. Measure correct first routing, total reviewer time including corrections, repeat handoffs, and unsupported suggestions. When evidence is missing, the system should defer. Keep the test offline and have the analyst confirm each route. Drop or redesign the idea if review effort consumes the time saved or if the approach fails an agreed control.

## Make one recommendation to VP Finance

> Approve two weeks of discovery led by the P2P owner. AP and Procurement will quantify the biggest avoidable causes and identify who can fix them. Finance Controls will confirm the guardrails. We’ll scope an offline AI comparison for ambiguous routing if the records and reviewer decisions support a credible test.

Bring back **the workload and supplier impact by cause, the confidence in the estimates, a named owner for the first fix, and the assumptions Finance needs to assess a business case**. That’s the evidence for the next investment decision.

[Open the discovery worksheet](templates/01-find-process-value.md)

[Next: Calculate the business case](topic-02-calculate-business-case.md)
