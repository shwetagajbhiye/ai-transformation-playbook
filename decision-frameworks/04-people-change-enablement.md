# Putting people at the heart of enterprise transformation

**Shweta Gajbhiye | Working draft v0.5 | 5 December 2026**

*Value-led. People-centric. Process-driven. Technology-enabled. Governance-embedded.*

## My perspective

I believe transformation is as much about people as it is about technology, processes and business outcomes.

People bring context, experience and perspectives that technology alone cannot provide. When we genuinely involve them in understanding problems, challenging assumptions and designing solutions, we create opportunities for meaningful collaboration and innovation.

A growth mindset means staying open to the possibility that our proposed solution is wrong. Resistance may tell us something we have missed: a process exception, an unrealistic workload assumption, an inaccessible interface or a control that matters. I would rather learn about that early than defend a solution after deployment.

As technology evolves, our responsibility as leaders is to help people develop the skills, confidence and judgment to work effectively alongside it. Successful transformation is not about making people adapt to technology. It is about designing an environment in which people and technology complement each other to create sustainable enterprise value.

## 1. Seven dimensions of people-centric transformation

| Dimension | Questions to explore | Practical evidence |
|---|---|---|
| Purpose and alignment | Why change? For whom? What will remain unchanged? | Shared problem statement and stakeholder feedback |
| Co-creation | Whose experience is missing? Who can challenge the design? | Frontline discovery, alternatives and recorded design changes |
| Culture and psychological safety | Can people report errors and disagree without retaliation? | Protected escalation paths and feedback closure |
| Capability development | What new knowledge, skills and judgment are needed? | Role-based practice and proficiency evidence |
| Human–technology collaboration | Which tasks are delegated, assisted or retained? | Task allocation, decision rights and fallback tests |
| Adoption and enablement | What prevents effective use? Is the new workflow better? | Eligible usage, task quality, workload and support patterns |
| Workforce evolution | How do roles, capacity and career opportunities change? | Role impact assessment, redeployment plans and workforce consultation |

The seven dimensions are my proposed synthesis, not a validated maturity scale. Apply them proportionately; a reversible workflow change does not need the same machinery as a high-impact enterprise deployment.

## 2. Design with people, not for an imagined average user

Begin with the people who perform, depend on or are affected by the work. Include different shifts, locations, seniority levels, accessibility needs and exception types. Involve employee representatives and relevant specialists when appropriate. Do not rely solely on management accounts of how work happens.

Use observation and interviews with permission, process data and representative examples. Separate what people say, what the evidence supports and what the team still needs to test. Avoid collecting unnecessary personal information. Provide a safe route for confidential concerns and communicate how feedback will be handled.

A practical discovery loop:

1. Listen: identify friction, hidden work, handoffs and constraints.
2. Challenge: ask whether the proposed outcome and assumptions match the observed problem.
3. Co-design: compare process-only, technology-assisted and human-led options.
4. Experiment: use a bounded environment and realistic scenarios, including failure paths.
5. Respond: document what changed because of feedback, what did not and why.
6. Revisit: evaluate whether people and business outcomes have improved; redesign if needed.

Do not equate consultation with consent or promise that every suggestion will be implemented. Explain which decisions are open to influence, who makes them, and how people can contest them.

## 3. Human–technology task and authority design

Do not automate a job title. Decompose work into tasks, judgment and accountability. Map each task to frequency, variability, data quality, consequence of error, need for human context, and reversibility. Select the intervention using the [Technology Decision Framework](01-technology-decision-framework.md).

| Pattern | Suitable work | Boundary |
|---|---|---|
| Human-led | Context-heavy judgment, negotiation, sensitive or exceptional decisions | Authorized person decides; tools may support |
| Deterministic automation | Stable rules, repeatable checks, known routing | Approved inputs and outputs; fallback for uncertainty |
| AI assistance | Interpretation, retrieval, draft suggestions | User can verify, reject or correct; no implied decision authority |
| Bounded autonomous execution | Tested, explicitly delegated low-risk actions | Enforced permissions, limits, observability and recovery |

A human-in-the-loop label alone is insufficient. Reviewers need access to evidence, time to assess it, the competence and authority to disagree, and a practical fallback. Test for automation bias with deliberately incorrect or ambiguous outputs. Monitor false acceptance, false rejection, review effort, escalation quality and downstream outcomes rather than maximizing acceptance rates. If review cannot be meaningful at expected volumes, reduce scope, redesign or stop.

AI confidence scores are not guarantees of correctness. Avoid displaying misleading certainty. A model or workflow cannot grant itself authority. Use the [Governance & Operating Model Framework](02-governance-operating-model.md) to define actual delegations, controls, incident response and release decisions.

## 4. Capability development and workforce evolution

Map current and future roles by tasks and responsibilities; identify what is removed, retained, added or changed. Discuss potential employment impacts transparently with HR, legal and employee representatives as appropriate. Do not promise that no role will change or treat released capacity as a headcount reduction without a separate, approved plan. Consider workload, compensation, career paths, inclusion, accessibility and local obligations.

Build role-based learning around actual work:

| Audience | Learning objective | Demonstration of proficiency |
|---|---|---|
| Leaders and sponsors | Value, limitations, trade-offs and decision rights | Explain why a solution should proceed, change or stop |
| Frontline users | New workflow, controls, exception handling, escalation | Resolve representative normal and ambiguous cases |
| Reviewers and process owners | Quality assessment, overrides and feedback | Identify an incorrect recommendation and exercise safe fallback |
| Engineers and service owners | Reliability, access, observability and recovery | Rehearse outage, rollback and incident response |
| Risk and control owners | Control boundaries, evidence and challenge | Verify mandatory controls independently of usage metrics |

Use practice, coaching, peer support and accessible learning materials. Training attendance is an activity indicator, not evidence of proficiency. Give people protected time to practice. Offer remediation and reassessment without using a single training score as an employment decision. Production access should depend on relevant verified competence and authorization, not just course completion.

## 5. Adoption is a hypothesis, not a mandate to maximize usage

Distinguish availability, exposure, use, proficient use and beneficial use. Define eligible tasks and users before calculating adoption. Legitimate manual handling, safety-related overrides or opting out of an unsuitable tool should not be penalized. Include users who did not receive access when assessing coverage; exclude cases outside the approved use boundary from eligible task rates, and report them separately.

| Metric | Definition | Interpretation |
|---|---|---|
| Readiness coverage | Users with access, training opportunity and support / affected users | Check missing groups and accessibility |
| Proficiency | Users demonstrating agreed tasks safely / users assessed | Report assessment coverage separately |
| Eligible workflow adoption | Eligible cases using intended workflow / eligible cases | Diagnose non-use, not individual compliance |
| Quality | Correct outcomes / reviewed cases; include class and severity breakdown | Guard against faster but worse work |
| Review burden | Active review, correction and rework time per case | Include in net time savings |
| Feedback closure | Actionable issues resolved or answered / issues due for response | Check unresolved severity and recurrence |
| Workload and experience | Representative feedback, backlog and overtime trends | Do not infer satisfaction from telemetry alone |
| Productive redeployment | Evidenced hours redirected to agreed activities / hours released | Not cash savings; cap at actual released hours |

Show numerator, denominator, period, missing data and owner. Do not treat an unknown baseline as zero. Assess trends across representative groups with privacy-preserving reporting and sufficient sample sizes. Avoid intrusive employee monitoring, public individual rankings or using diagnostic feedback as a punitive performance score. Agree access, purpose and retention for any people-related measurement. Measure unintended effects as seriously as benefits.

## 6. Embed enablement throughout the lifecycle

| Stage | People-related work | Evidence / decision |
|---|---|---|
| Discover | Stakeholder mapping, listening, impact hypotheses | Affected groups identified; missing voices recorded |
| Diagnose | Work observation, barriers, task and skill analysis | Root causes and workload assumptions challenged |
| Design | Co-design future roles, authority, accessibility and support | Role and task boundaries reviewed by accountable owners |
| Validate | Scenario practice, usability, failure and override tests | Proficiency and control thresholds agreed and tested |
| Deliver | Phased rollout, protected learning time, coaching and fallback | Readiness and release conditions satisfied |
| Realize & evolve | Adoption, workload, quality, benefits and feedback reviews | Sustain, adjust, pause or retire based on evidence |

This is an iterative cycle rather than a communication workstream at the end of delivery. A material control failure, unsafe workload or inability to review effectively may require an immediate pause. Low usage alone is a signal to investigate, not an automatic reason to expand access or force compliance.

## 7. Accountability and operating rhythm

The sponsor explains purpose and resolves funding or structural barriers. The business process owner is accountable for the new workflow and adoption outcomes. Line managers enable time, coaching and role transition. A change lead coordinates stakeholder engagement, learning and feedback; the technology owner fixes tool and access issues. HR and relevant employee representatives support responsible workforce decisions. Finance and the benefits owner validate actual use of released capacity. Risk/control owners verify controls; internal audit retains independent assurance responsibilities.

Assign a named decision owner and due date for material feedback. During a bounded pilot, review operational and support evidence frequently; review adoption and benefits together at agreed intervals. Set the actual cadence according to risk and scale. Keep a record of decisions and why issues are accepted, mitigated or escalated.

## 8. When I would not scale

- Affected groups cannot access or safely use the solution.
- Human review is ceremonial, under-resourced or cannot reject incorrect outputs.
- Adoption improves but quality, control effectiveness or employee workload deteriorates beyond agreed limits.
- Benefits rely on redeployment or workforce changes for which no credible plan exists.
- Feedback identifies unresolved high-impact harm or a mandatory control failure.

These are proposed decision criteria. Mandatory controls are non-negotiable; other thresholds need agreement before testing. A redesign or a decision to stop is a legitimate outcome of learning.

## 9. Practical assets and research foundation

Use the [People & Change Enablement Canvas](../templates/05-people-change-enablement-canvas.md), apply it to the [invoice scenario](../case-studies/05-invoice-people-change.md), and connect evidence to the [Value Realization Framework](03-value-realization-framework.md).

This approach draws on [Prosci ADKAR](https://www.prosci.com/methodology/adkar) for individual change barriers, [Amy Edmondson (1999), Psychological Safety and Learning Behavior in Work Teams](https://doi.org/10.2307/2666999) for the relationship between interpersonal safety and team learning, and the [NIST AI RMF Govern playbook](https://airc.nist.gov/airmf-resources/playbook/govern/) for defined human oversight roles and risk-related training. These are attributed foundations, not claims of a new industry standard or endorsement. The seven dimensions, metrics, gates and operating choices are proposed for practitioner review; they have not been empirically validated.
