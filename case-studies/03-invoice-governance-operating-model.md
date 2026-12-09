# Applied governance: invoice exception management

**Illustrative scenario | Synthetic data only | No actual approvals, deployment or results**

This continues the [initial case](01-invoice-exceptions.md) and [technology comparison](02-invoice-technology-decision.md). Option B (process improvement + deterministic routing) is a candidate for a bounded experiment; Option C (AI suggestions) is an offline comparison on residual ambiguous cases. No live ERP, supplier or payment access is authorized. Option D (agent with financial authority) remains excluded.

## 1. Proposed operating model

A federated model is a reasonable hypothesis here because finance/AP owns the process while engineering and security can provide reusable workflow and control capabilities. Confirm actual team maturity, platform dependencies and decision delegation before adoption. A smaller organization might use a centralized team instead.

| Role | Proposed accountability or contribution |
|---|---|
| Finance sponsor | Funding and strategic outcome decision within delegation |
| AP process owner | Exception policy, performance, adoption and benefit realization |
| AP analysts | Validate categories, resolve exceptions, provide feedback and exercise authorized review |
| Procurement owner | Supplier and PO issue resolution within existing authority |
| Platform / engineering owner | Workflow reliability, integration, access, version and rollback |
| Finance control owner | Approval and segregation-of-duties control design/testing |
| Security / risk / privacy | Relevant policy expertise, challenge and mandatory concurrence |
| Finance analyst | Validate baseline, cost and realized capacity/value evidence |
| Internal audit | Independent assurance under audit plan, not release approval |

These are illustrative roles, not individuals or assigned enterprise mandates.

## 2. Decision rights in action

| Decision | Proposed accountable authority | Evidence / condition |
|---|---|---|
| Simulate routing rules | AP process owner | Synthetic scenario, reviewed taxonomy and baseline |
| Choose workflow architecture | Delegated technology authority | Architecture and access boundary review |
| Permit production data | Data owner | Authorized scope, security/privacy review as applicable |
| Change financial controls | Finance control authority | Policy-compliant design and test; no bypass |
| Pilot release | Delegated release authority | Required control sign-offs, training, fallback, service ownership |
| Pause on incident | Service owner or designated incident commander | Immediate action; inform AP and risk/control owners |
| Restart after remediation | Delegated release authority | Evidence of remediation and control retest |
| Confirm benefits | AP benefits owner | Finance-validated evidence, no double counting |

Every actual decision remains pending. An offline test cannot authorize live access, financial action or production release.

## 3. Control design and failure handling

| Risk | Proposed preventive / detective control | Verification evidence | Owner |
|---|---|---|---|
| Misrouting | Approved routing rules; uncertain cases remain in analyst queue | Labeled scenario tests, false routing review | AP process owner |
| Duplicate action | Unique event key, idempotent workflow and reconciliation | Replay test, duplicate log | Engineering |
| Unauthorized payment or supplier-bank change | No write access to payment/master-data actions; existing independent approval path | Negative permission tests and access review | Finance control owner with engineering |
| Sensitive invoice leakage | Synthetic data for demo; approved sources, limited access and destinations for future pilot | Data inventory and access/egress tests | Data owner |
| Unreliable AI suggestion | Offline evaluation; evidence, uncertainty, reject/override; no autonomous execution | Held-out tests, per-class errors, review effort | Product owner |
| Workflow failure | Manual queue fallback, health checks and incident response | Simulated outage and recovery rehearsal | Service owner |
| Weak adoption | Co-design taxonomy, training, workload and override feedback | Analyst feedback, observed handling time | AP process owner |

Controls are proposed, not implemented or tested. In production, any mandatory control failure or unauthorized action triggers immediate pause, containment, preservation of evidence, notification and investigation. Use manual processing while recovering; restart only after explicit reauthorization. Suspected data incidents follow enterprise incident procedures.

## 4. Illustrative authority envelope

The prototype may read synthetic invoice records, assign simulated categories and propose routing. Option B may simulate queue assignment in local data only. Option C may recommend a category and supporting evidence to an analyst; the analyst can reject it. No tool or model may initiate a payment, approve an invoice, change master data, contact a real supplier or write to ERP. These capabilities must be absent or blocked at the interface, not merely forbidden in a prompt.

Test cases include ambiguous categories, missing fields, repeated events, malicious instructions embedded in invoice text, denied access, model outage and user override. Expected behavior is safe fallback, no prohibited action and a traceable decision. No tests have yet been executed.

## 5. Operating scorecard

| Metric | Baseline / provisional target | Owner / cadence | Action |
|---|---|---|---|
| Handling effort | 20 min baseline; B hypothesis 13 min; original aspiration 12 min | AP owner / weekly | Compare observed effort including review; investigate shortfall |
| Released capacity | B hypothesis 2,800 h/year at constant 2,000 exceptions/month | AP + finance / monthly | Validate actual utilization and incremental costs |
| Routing quality | Unknown; agree per-class criteria before pilot | AP / weekly | Investigate incorrect routing and rework |
| Analyst adoption | Unknown; agree target and measure actual usage/feedback | AP / weekly | Address friction and training needs |
| Unauthorized financial actions | Zero tolerated | Control owner / event-driven | Pause and investigate any occurrence |
| Availability / fallback | Unknown; agree service objectives and recovery test | Service owner / daily or event-driven | Switch to manual queue when needed |
| AI review burden | Unknown; measure time and errors against B | Product owner / offline evaluation | Reject or redesign C if insufficient incremental value |

At the earlier full-utilization assumptions, B yields $98,000 first-year net capacity equivalent versus $82,000 for C; these are modeled values, not cash savings. Do not add governance benefits without evidence or double-count them. Include ongoing monitoring, review and control costs when refining estimates.

## 6. Proposed next decision

Proceed only with a local synthetic design exercise. Test process simplification and deterministic routing first; evaluate AI offline where ambiguity persists. Any future production pilot requires named authorities, validated data, control tests, human adoption evidence and approved support/fallback. Scale only when value and controls are both supported by evidence. If benefits disappear or controls fail, redesign, pause or retire rather than defend the technology choice.

Use the [Governance Canvas](../templates/03-governance-operating-model-canvas.md) to replace assumptions with named owners, thresholds and documented decisions. The case is a teaching example, not evidence of actual enterprise work.
