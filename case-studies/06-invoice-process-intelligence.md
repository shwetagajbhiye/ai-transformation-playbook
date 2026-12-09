# Applied process intelligence and excellence: invoice exceptions
**Synthetic example | Not a measured business outcome**

Continuing the [original case](01-invoice-exceptions.md), [technology decision](02-invoice-technology-decision.md) and [value model](04-invoice-value-realization.md), I would first investigate why exceptions arise and how work flows. Option B remains a candidate (process improvement and deterministic routing). Option C remains offline AI suggestions on residual ambiguous cases; no live systems or financial authority.

## 1. Separate planning assumptions from demo observations

Planning assumptions remain 10,000 invoices/month, 2,000 exceptions, 20 active minutes per exception, 48-hour median elapsed time and $60/hour. Option B hypothesizes 13 minutes; 12 minutes and 36 hours remain original aspirations. None has been measured. The [toy event log](../examples/process-intelligence/synthetic-events.csv) contains 12 fabricated completed cases. It is intentionally constructed, not sampled from the planning population. It has no verified active work duration, control-test evidence or invoice-level denominator.

## 2. Reproducible descriptive analysis

Run the [local analysis script](../examples/process-intelligence/analyze.py) (Python 3, no dependencies). The [expected output](../examples/process-intelligence/expected-output.txt) is generated from the CSV.

| Metric | Toy result | Interpretation |
|---|---:|---|
| Cases / completed | 12 / 12 | All cases deliberately closed |
| Events | 68 | Synthetic event count |
| Median elapsed time | 48 hours | Calendar time only |
| P90 elapsed time | 72 hours | Nearest-rank method; small sample |
| Repeated investigation | 4/12 (33.3%) | Constructed pattern, not validated waste |
| Standard path | 8/12 | Open → classify → investigate → authorized review → close |
| Clarification loop | 4/12 | Extra clarification and repeated investigation |

Do not infer causality or productivity from these data. The label “Authorized review” is a simulated event, not evidence that a real authorization occurred.

## 3. Challenge the pattern

The repeat investigation could reflect missing PO data, a legitimate complex dispute, an inconsistent taxonomy or a logging artifact. Interview analysts and procurement, inspect original case records with authorization, check category quality and compare cases of similar complexity. A meaningful future analysis must include open cases, multiple exceptions per invoice, representative periods and actual work intervals. Approval delay requires investigation, not automatic removal of the approval.

## 4. Proposed redesign and experiment

Clarify exception categories and ownership, validate PO references upstream where appropriate, route known types using reviewed deterministic rules, keep ambiguous cases in a human queue, and preserve existing approvals. Measure matched active handling effort including review, elapsed median/P90, misrouting and downstream rework, readiness and control exceptions. Do not assume the toy log supports any target. Test B versus standard work A; test C offline only if residual ambiguity warrants it. Stop on mandatory control failure. Process owner and finance control owner must approve any changed controls.

## 5. Connect prevention to value without double counting

At constant 2,000 exceptions/month, 20 → 13 minutes implies 2,800 potential annual hours. If prevention reduces exceptions to 1,800/month while handling falls to 13 minutes, compare 2,000×20 with 1,800×13 per month: 3,320 annual potential hours, only 520 more than the constant-volume B scenario. These are scenario assumptions, not observed improvements. The prior base case remains 1,750 released hours after ramp and 1,050 productively used hours; do not layer prevention into that estimate without revising the model and attribution. Confirm the changed demand, use of released capacity and incremental cost with benefits owner and finance.

Decision: use the toy log to demonstrate analysis concepts only. Gather evidence before an enterprise pilot. See the [canvas](../templates/06-process-intelligence-excellence-canvas.md) and [governance case](03-invoice-governance-operating-model.md).
