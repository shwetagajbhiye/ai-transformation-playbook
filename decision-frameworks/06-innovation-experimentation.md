# Innovation & Experimentation Framework
**Shweta Gajbhiye | Technology & Enterprise Transformation Leader | Working draft v0.7**

*Value-led. People-centric. Process-driven. Technology-enabled. Governance-embedded.*

## My perspective

I believe innovation begins with curiosity and the willingness to challenge existing assumptions. Innovation is not limited to emerging technologies. It can mean simplifying a process, improving an employee experience, rethinking an operating model or finding a better way to solve a familiar problem.

Not every experiment needs to succeed, but every experiment should help us learn. I want people to feel empowered to explore different ideas, question my assumptions and challenge the solution we are building. The objective is not to defend an idea; it is to understand whether the idea can create meaningful value responsibly.

## 1. Innovation as an enterprise capability

Distinguish incremental improvement, adjacent innovation and exploratory innovation by uncertainty and intended outcome, not technological fashion. Manage a portfolio of hypotheses with different evidence needs and risk profiles. Use smaller reversible commitments early; increase investment only as evidence improves. Keep an explicit capacity and budget for discovery, but avoid an arbitrary universal split between horizons. Record opportunity cost and ownership; a successful demo without a business owner is not a scale decision.

| Lens | Innovation question |
|---|---|
| Value | What problem is worth solving, for whom, and how will we know? |
| People | Whose experience, feedback and skills are needed? |
| Process | What work, decision or customer journey would change? |
| Technology | What alternatives and dependencies matter? |
| Governance | What is authorized, reversible, safe and accountable? |

## 2. Six-stage evidence loop

| Stage | Evidence and outputs | Decision |
|---|---|---|
| Explore | Problem statement, affected people, alternative explanations | Is discovery warranted? |
| Hypothesize | Falsifiable claim, comparator, evidence gaps and constraints | Is a test worthwhile? |
| Experiment | Smallest useful test, success/failure criteria, cost cap, permission boundaries | Is this experiment authorized? |
| Evaluate | Results, uncertainty, counterevidence, quality, adoption, costs and guardrails | What did we actually learn? |
| Decide | Scale / iterate / pivot / stop with reason and accountable authority | What commitment is justified? |
| Industrialize | Product and process ownership, integration, support, skills, controls and verified benefits | Is production or expansion authorized? |

The loop is iterative. Scale means an authorized next commitment, not permission for unrestricted production. It is possible to return to discovery after an experiment invalidates the original problem statement.

## 3. Experiment design and evidence discipline

Define the population, unit of analysis, outcome, comparator, baseline, data provenance and measurement plan before the test. State the hypothesis and a result that would change your mind. Agree sample size or precision requirements with an analyst; small samples are useful for learning but not proof. Use randomized or matched comparisons where appropriate; otherwise document confounding, selection bias, seasonality and case-mix differences. Separate exploratory observations from confirmatory tests. Report all meaningful outcomes, not only favorable metrics. Include human review, rework, support and integration costs. Do not change acceptance thresholds after seeing results without recording the change and treating the result as exploratory.

| Experiment type | Appropriate evidence | Limitations |
|---|---|---|
| Discovery interviews / observation | Multiple perspectives and evidence gaps | Opinions do not establish prevalence |
| Prototype / synthetic simulation | Feasibility and workflow questions | No real-world effectiveness claim |
| Offline model evaluation | Held-out representative labels, error classes, review effort | Cannot establish live adoption or safety |
| Bounded enterprise pilot | Authorized data, comparator, control evidence, user outcomes | Scope and sample limit generalization |
| Phased deployment | Operational readiness, monitoring and sustained benefits | Requires release authority and rollback |

## 4. Governance proportional to risk

Propose a low-risk sandbox for synthetic data and read-only prototyping; a controlled evaluation for approved enterprise data without production actions; and separately authorized pilot and production environments. Data owner, security, privacy and risk requirements apply in each context. Define allowed inputs, tools, outputs and users. Prevent prohibited actions technically; do not rely on prompt instructions. Set hard stop rules for control failures or unexpected exposure, spending caps, incident escalation and deletion of experimental data. An autonomous agent must not inherit operational authority just because a prototype works.

## 5. Learning and investment decisions

- **Iterate** if the hypothesis remains plausible and a specific evidence gap can be resolved with bounded additional effort.
- **Pivot** if the problem matters but the tested mechanism is not promising, or the evidence reveals a more valuable problem.
- **Stop** if the value hypothesis is invalidated, costs cannot be justified, mandatory controls fail without an acceptable remedy, or no accountable owner exists.
- **Scale** only when quality, human readiness, feasibility, economics and mandatory controls meet the agreed criteria, and a designated authority approves the next scope.

Use the [Technology Decision Framework](01-technology-decision-framework.md), [Governance Framework](02-governance-operating-model.md), [Value Framework](03-value-realization-framework.md), [People Framework](04-people-change-enablement.md) and [Process Framework](05-process-intelligence-excellence.md) to assess evidence. Avoid innovation theater: number of prototypes, hackathons and model calls are activity indicators, not outcomes. Track hypothesis decisions, time to learn, repeated failure modes, validated benefits, reusable components with named maintainers, and experiments stopped early. Avoid rewarding teams for favorable results rather than rigorous learning.

## 6. Industrialization is a separate decision

Before scaling, define target architecture, data lineage, integration and service levels; cost model and benefits ownership; process documentation and exception paths; proficiency and support; monitoring, release approval, incident response, rollback, change control and retirement criteria. Preserve the experiment record and communicate what did not work. Transfer ownership deliberately rather than leaving a prototype with its original builder.

Use the [Experiment Canvas](../templates/07-innovation-experiment-canvas.md) and [worked example](../case-studies/07-invoice-innovation-experiment.md). The loop synthesizes [Design Council Framework for Innovation](https://www.designcouncil.org.uk/resources/framework-for-innovation) and [Lean PDCA](https://www.lean.org/lexicon-terms/pdca/) with the enterprise decision lenses. No claim of novel or empirically validated method is made.
