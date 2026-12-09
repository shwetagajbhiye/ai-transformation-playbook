# The transformation methodology

**Version 0.1 | Working draft**

## Five principles, applied together

| Lens | My leadership commitment | Evidence I expect |
|---|---|---|
| Value-led | Define success before selecting a solution; include customer, financial, operational and risk outcomes. | Baseline, target, benefit owner, measurement method and cost assumptions |
| People-centric | Involve those who perform, own and experience the work; make room for dissent. | Stakeholder perspectives, decision rights, adoption barriers, training and feedback |
| Process-driven | Understand the end-to-end system before optimizing individual activities. | Current-state map, variation and root-cause evidence, future-state design |
| Technology-enabled | Select the simplest adequate intervention; compare alternatives and consider the total lifecycle cost. | Options analysis, data and integration readiness, tests and architecture decisions |
| Governance-embedded | Build accountability, risk management and controls into design and operations. | Risk register, control owners, test evidence, approvals and escalation routes |

Value is the starting intent and the outcome to verify. Governance is continuous, not a final approval. People are participants and decision-makers, not merely recipients of change.

## The lifecycle

```mermaid
flowchart LR
    A[Discover] --> B[Diagnose]
    B --> C[Design]
    C --> D[Validate]
    D --> E[Deliver]
    E --> F[Realize and evolve]
    F --> A
    D -. New evidence .-> B
    E -. Control or adoption gap .-> C
```

Each stage uses all five lenses. The diagram is a learning loop, not a waterfall. Evidence can trigger a return to any earlier stage, a smaller scope or a decision to stop.

| Stage | Questions to resolve | Minimum output | Decision before proceeding |
|---|---|---|---|
| Discover | Whose problem is this? Why does it matter now? Where do people interpret unstructured material or use judgment that AI might help with? | Problem charter, stakeholder map, initial outcome and AI hypotheses | Is this worth investigating, and is there an accountable sponsor? |
| Diagnose | What causes the problem? How reliable are the data? Where does the work actually flow? | Baseline, process variants, root-cause hypotheses and evidence gaps | Is the problem sufficiently understood to compare alternatives? |
| Design | Can the problem be removed, simplified or solved without new technology? What risks change? | Options, future-state process, ownership model, architecture and preliminary business case | Which option is worth testing? What is explicitly out of scope? |
| Validate | Does it work under realistic conditions? Are controls and adoption viable? | Pilot evidence, feedback, cost revision, risk/control test results | Proceed, revise, pause or stop? |
| Deliver | Can the organization operate and support the change safely? | Release plan, operational ownership, training, monitoring, rollback and sign-offs | Is the solution ready for controlled rollout? |
| Realize and evolve | Are benefits actually occurring? What changed unexpectedly? | Benefits review, control monitoring and learning backlog | Sustain, scale, redesign or retire? |

## Decision rules I would apply

1. Start with the problem and desired outcome. Distinguish observed facts, hypotheses and assumptions.
2. Compare at least a no-change option, a process-only option and a technology-enabled option where relevant. Surface candidate AI uses in discovery and compare them with process redesign and conventional automation before committing to a solution.
3. Do not use weighted scores to override legal, safety, security or mandatory control requirements. Unresolved mandatory controls block affected deployment.
4. Identify a business owner who is accountable for realized benefits, not just a project sponsor who approves funding.
5. Define a testable hypothesis and explicit stop conditions before the pilot. Use representative data, including difficult and low-frequency cases.
6. Require an operating model for monitoring, exceptions, support and continuous improvement before scaling.
7. Treat benefits as hypotheses until measured. Distinguish capacity released from cash savings; track disbenefits and ongoing operating cost.

## Choosing the intervention

| Intervention | When I would consider it | What I would challenge |
|---|---|---|
| Remove or simplify | Work is redundant, policy creates avoidable complexity, handoffs add delay | Is the activity required by a legitimate control? |
| Standardize or improve | Variation and unclear ownership drive inconsistency | Is variation necessary for valid business needs? |
| Deterministic automation | Stable, explicit rules and reliable inputs | How are exceptions, access and rule changes handled? |
| AI-assisted workflow | Unstructured information or ambiguous classification creates friction | Can performance be measured? What happens when the model is wrong? |
| Agentic workflow | Multi-step, context-dependent decisions genuinely require bounded autonomy | Is autonomy necessary? Are permissions, approval, evaluation and fallback sufficient? |
| No intervention yet | Value, evidence or readiness is insufficient | What new evidence would justify revisiting the decision? |

For detailed technology selection, see the [Technology Decision Framework](../decision-frameworks/01-technology-decision-framework.md) and [Technology Decision Record](../templates/02-technology-decision-record.md).

These choices are not a maturity ladder. A process improvement may be a better outcome than an AI deployment. A hybrid design can be appropriate when different steps have different needs.

## Operating accountability

The sponsor owns strategic alignment and funding decisions. The process owner owns future-state performance. The benefits owner validates value with finance. Technology and data owners own design, reliability and lifecycle support. Risk/control owners define and verify requirements and escalation. Frontline teams and affected users shape the design and report adoption or usability barriers. Specific names and decision authorities must be recorded for each initiative; roles may be combined where appropriate without weakening necessary segregation of duties.

## Learning and challenge

At every review I want the team to ask: What have we learned that changes our understanding of the problem? What evidence contradicts our preferred solution? Who has not been heard? What are we willing to stop doing?

The purpose of a decision gate is to improve a decision, not to defend a prior investment. A pilot that shows a solution is unsuitable can be a valuable result.

## Limits

This draft is intended for bounded enterprise transformation initiatives. It is not a substitute for sector-specific compliance, architecture standards, formal risk acceptance, program management or statutory requirements. The lifecycle and decision rules are my proposed synthesis and require practical validation. See [research notes](../research/01-foundations.md).
