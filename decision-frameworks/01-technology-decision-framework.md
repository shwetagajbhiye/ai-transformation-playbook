# Choosing the Right Technology for the Right Problem

**Shweta Gajbhiye | Technology & Enterprise Transformation Leader**  
**Version 0.2: draft for author review | 4 December 2026**

*Value-led. People-centric. Process-driven. Technology-enabled. Governance-embedded.*

## My perspective

I believe one of the most important capabilities of a technology leader is knowing not only what technology can do, but when and where it should be applied.

Every emerging technology brings new possibilities. However, innovation should not be confused with increasing technological complexity.

Sometimes the best solution is to eliminate an unnecessary process step. Sometimes it is to improve data quality, redefine ownership or simplify a business rule. Other times, automation, artificial intelligence or an intelligent agent may unlock capabilities that were previously impossible.

My approach is to remain curious about the problem and open-minded about the solution. Technology decisions should be guided by business value, organizational readiness, process maturity, technical feasibility and governance requirements. The objective is not to build the most sophisticated solution. It is to build the most appropriate, sustainable and valuable solution for the enterprise.

## 1. Start with a task and an outcome, not a technology label

Use the [Transformation Decision Canvas](../templates/01-transformation-decision-canvas.md) to establish the business problem, end-to-end process, baseline, affected people and mandatory controls. Then break the process into tasks and decisions. A single process may contain predictable transactions, ambiguous documents and consequential approvals. Each deserves a different intervention.

Process intelligence helps us understand what happens; process excellence helps us change what happens; automation executes defined work; AI makes inferences or generates outputs; agentic AI can dynamically choose actions within a delegated boundary. Innovation can come from any combination, including a new operating model with no new technology.

## 2. Intervention options

| Option | Good fit | Evidence or prerequisite | Challenge before adoption |
|---|---|---|---|
| Maintain current state | Small or uncertain opportunity; change costs exceed benefits | Baseline and consequences of doing nothing | Are hidden risks or customer impacts being overlooked? |
| Process excellence | Waste, preventable demand, unnecessary handoffs, unclear ownership | Process observations and validated root causes | Does removal weaken a required control? |
| Process intelligence | Unknown bottlenecks, variation, rework or conformance | Reliable event data or credible observations | Are the logs complete and the findings causal or merely descriptive? |
| Existing platform configuration | Native ERP/workflow capability meets requirements | Fit-gap analysis, supported configuration | Could configuration replace unnecessary custom development? |
| Deterministic automation | Stable explicit rules and reliable structured inputs | Defined rules, exceptions, data and interfaces | Can an API or workflow replace brittle UI automation? |
| Intelligent automation | Predictable workflow with an uncertain interpretation step | Measurable extraction/classification quality and review path | Can the probabilistic step remain separate from consequential actions? |
| Predictive AI / ML | Forecasting, classification, ranking or anomaly detection | Representative data, baseline model, measurable errors | Will drift, bias or false negatives undermine outcomes? |
| Generative AI | Language synthesis, retrieval, drafting, unstructured information | Trusted sources, grounding and task-level evaluation | Would search, templates or classical ML perform adequately? |
| Bounded agentic AI | Adaptive multi-step task where a fixed workflow is insufficient | Testable goal, restricted tools, policy limits, verifiable outcomes | Is autonomous action actually needed? Can it be reversed or interrupted? |
| Human-led / hybrid | Judgment, negotiation, sensitive decisions, or unresolved ambiguity | Clear decision authority, time and expertise | Is technology supporting judgment or simply moving hidden work to people? |

The table is a menu, not a maturity ladder. Compare options in parallel. Process intelligence can run throughout; AI can help diagnose a problem before a redesigned process is stable. A human-led design is not a failure of automation.

## 3. Decision logic

```mermaid
flowchart TD
    A[Define task, problem and measurable outcome] --> B{Evidence sufficient to compare?}
    B -->|No| C[Investigate with people and process data]
    C --> A
    B -->|Yes| D[Compare no change, process, existing systems and technology options]
    D --> E{Any mandatory requirement unresolved?}
    E -->|Yes| F[Block affected deployment; redesign or gather evidence]
    F --> D
    E -->|No| G[Compare fit, readiness, lifecycle value and complexity]
    G --> H[Choose bounded experiment and human decision rights]
    H --> I{Pilot meets outcome and guardrails?}
    I -->|No| J[Revise, pause or stop]
    J --> D
    I -->|Yes| K[Approve controlled rollout only with operating readiness]
    K --> L[Measure actual benefits and monitor controls]
    L --> A
```

For technology-enabled tasks, I would ask these questions in design (not as a rigid implementation sequence):

- Can we remove demand, simplify work or use an existing platform feature?
- Are rules and inputs sufficiently stable for a deterministic implementation? Prefer supported interfaces over UI bots where viable; use UI automation when constraints justify it.
- Is uncertainty primarily about interpreting data? Compare classical ML, document extraction and language models on the actual task; keep authoritative business rules separate.
- Does the task genuinely require dynamic planning and tool selection? If not, a fixed AI-assisted workflow is often easier to evaluate and govern.
- Does a human need to exercise judgment or retain authority? Design the review experience, escalation and capacity; do not just add a nominal approval button.

## 4. Non-negotiable gates

Record each as PASS (evidence verified), CONDITIONAL (requirement unmet or evidence incomplete), FAIL (unacceptable as designed) or N/A (documented justification and owner approval). A conditional or failed mandatory gate blocks the relevant rollout; it cannot be offset by a higher value score. A sandbox experiment may proceed only under separately approved boundaries.

| Gate | Evidence needed | Accountable role |
|---|---|---|
| Business purpose and authority | Named sponsor, scope, process/benefit owner and approval rights | Business sponsor |
| Data protection and security | Authorized data use, least privilege, approved environment, retention and threat review | Data/security owner |
| Mandatory business controls | Segregation of duties, authority limits, control test and audit evidence | Control owner |
| Operational safety | Failure handling, fallback, rollback or compensating actions, service ownership | Technology and process owners |
| AI-specific assurance (where applicable) | Representative task tests, error impact, adversarial tests, human oversight and monitoring | AI system owner with risk/control owners |

A gate passing in design does not mean it passes in production. Revalidate after changes to models, data, interfaces, permissions, policy or scope. This framework does not replace applicable law, enterprise policies or formal risk acceptance.

## 5. Compare feasible options across the five leadership lenses

Use the [Technology Decision Record](../templates/02-technology-decision-record.md) to capture rationale. For a shortlist, assign 1–5 per lens using evidence: 1 = materially weak, 2 = significant gaps, 3 = adequate with known trade-offs, 4 = strong, 5 = strong with convincing evidence. Mark U if insufficient evidence; do not silently score unknowns as zero or average. Document assumptions and confidence separately. A score is comparative judgment, not measured probability.

| Lens | Suggested weight | What a strong option demonstrates |
|---|---:|---|
| Value-led | 30% | Credible incremental benefits vs baseline, full lifecycle costs, sensitivity and named benefit owner |
| People-centric | 20% | Usable design, realistic review burden, clear ownership, feedback and adoption plan |
| Process-driven | 20% | Addresses root causes, fits end-to-end flow and handles legitimate exceptions |
| Technology-enabled | 15% | Suitable data, integration, testability, maintainability, performance and exit path |
| Governance-embedded | 15% | Residual risk within tolerance, effective controls, traceability and operational accountability |

Weights are an illustrative starting point, not an empirical model. Agree them before assessing candidates, adjust for context and test whether different plausible weights change the decision. Governance scoring compares strengths beyond mandatory gates; it never replaces them. The no-change comparator must also be assessed for risks. Use the weighted sum of ratings times weight divided by 5 to express a score out of 100; do not rank a row with any U. If small changes flip the ranking, collect better evidence or run a comparative experiment rather than declaring a winner. Avoid counting the same benefit in multiple lenses.

## 6. Make autonomy an explicit design decision

| Design | What the system may do | Control pattern |
|---|---|---|
| Inform | Retrieve and summarize evidence | Authorized read-only sources, provenance, review |
| Recommend | Classify, propose or draft a next action | Clear rationale and escalation; human owns consequential decision |
| Execute fixed workflow | Perform predefined authorized actions | Policy and schema validation, access limits, idempotency and logs |
| Bounded adaptive execution | Choose tools and steps inside a specific delegated objective | Allowlisted tools, least privilege, action approval boundaries, budgets/time limits, monitoring and stop switch |

Fixed workflows can execute automatically without being agents. Agent autonomy is about dynamic choice, not a synonym for an API call. Some tasks must remain human-controlled regardless of technology capability. Test tool misuse, untrusted instructions in retrieved content, duplicate actions, stale data, escalation, denied permissions and recovery. Prefer dry-run and read-only evaluation before enabling writes. A model's confidence or self-assessment is not sufficient approval evidence.

## 7. Decide, test and revisit

Record the proposed decision (maintain / investigate / pilot / revise / scale / stop), alternatives and rejected options, evidence, uncertainty, accountability and next review. Use pre-agreed acceptance and stop criteria; compare against simpler baselines and evaluate the full process, including downstream rework, user effort, cost, security and quality. Include a feedback channel for people closest to the work.

The question is not whether the technology works in isolation. It is whether the intervention improves the system responsibly, in context. Revisit decisions when the problem changes or evidence contradicts assumptions. See [worked decision comparison](../case-studies/02-invoice-technology-decision.md).

## References and status

- [Lean Enterprise Institute: What is Lean?](https://www.lean.org/explore-lean/what-is-lean/): informs the emphasis on value and waste removal.
- [NIST: AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/): informs continuous AI risk governance and measurement; no compliance claim is made.
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents): informs the distinction between predefined workflows and adaptive agents and the case for proportional complexity. Vendor engineering guidance, not a neutral enterprise standard.

The intervention taxonomy, gates, scoring and autonomy model are a proposed synthesis for author review; they have not been empirically validated. No source's proprietary template is reproduced. See [research foundations](../research/01-foundations.md).
