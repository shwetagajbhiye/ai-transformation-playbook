# 3. Choose the intervention and platform

[Back to the Playbook README](README.md) · [Back to Topic 2](topic-02-calculate-business-case.md) · [Open the decision worksheet](templates/03-choose-intervention-and-platform.md)

**Decision for VP Finance and the P2P owner.** Which change should we test, and what must the technology prove before we commit?

I’d bring the exception breakdown from discovery and the option economics from the business case into the same meeting. Ask the AP lead to show actual handoffs, the technology owner to show what the existing workflow can already do, and Finance Controls to confirm who can see the records and take action. Settle the workflow and authority questions before shortlisting a platform.

## Assign the intervention to the work

| What the P2P team finds | What I’d choose | Evidence that could change the choice |
|---|---|---|
| A valid PO reference is often missing at intake. | Fix supplier instructions and use an intake validation rule where the requirement is explicit. | If the PO often does not exist when the invoice arrives, address the purchasing workflow with Procurement. |
| A recognized mismatch has an explicit owner and routing rule. | Use rules-based routing in the existing workflow if it can handle fallbacks and record the decision. | If ownership varies in practice, agree the policy and check routing against a representative set of cases. |
| A case is ready for approval but the approver is unavailable. | Fix queue ownership, delegation, or escalation. | Use timestamps to verify time spent waiting for approval and confirm the delegated authority with Finance Controls. |
| An analyst reads supplier correspondence, invoice notes and policy to decide where an ambiguous case belongs. | Compare a read-only AI copilot that recommends an owner and cites its evidence with current analyst triage and any workable rule. The analyst confirms the route. | Drop the AI option if source records are unreliable, reviewer agreement is weak, or review and correction erase the benefit. |
| The workflow needs to perform multiple dependent actions with changing context. | Consider a bounded agent only where that need is demonstrated and permissions, approvals, and fallback can be tested. | For this P2P case, routing advice is the candidate task. The case provides no evidence that autonomous actions are needed. |

**Use the business case to set the boundary.** In the synthetic comparison, adding AI to rules creates $9,000 of incremental time value against $40,000 in extra first-year costs. I’d authorize the process-change test first and reserve an offline comparison for ambiguous cases if discovery supports it. Use $9,000 as the first-year incremental cost ceiling if the modeled labor capacity is the entire benefit and Finance requires economic break-even. Ask for setup and recurring costs separately, at forecast eligible volume. A platform demonstration can show feasibility. Rollout funding still depends on incremental value, adoption, and assurance.

## Give every candidate the same cases and acceptance criteria

Start with the ERP or workflow capabilities you already have. If they leave a gap, compare an extension or a new platform against that gap. Give each candidate the same permitted cases, instructions, and time limits. Have AP reviewers agree reference routes before the comparison and keep those answers out of the materials used to configure the demo. Include missing evidence, common errors, and cases that need escalation.

| What I’d ask the candidate to demonstrate | How I’d judge it |
|---|---|
| **Workflow fit.** Show a clear match, a mismatch with an explicit routing rule, and an ambiguous exception. | Show what happens in the AP queue, whether analysts need a second screen, and how an override or fallback works. |
| **AI usefulness.** Suggest an owner and cite the records that support the choice. Defer when evidence is missing. | Compare correct first routing, unsupported suggestions, and total analyst minutes including review and corrections. Report results separately for eligible ambiguous cases. |
| **Access and authority.** Use approved records under role-based access. Log the recommendation, evidence, and reviewer decision. | Verify that restricted records stay inaccessible and the workflow cannot post, release payments, or change supplier bank details. A failed mandatory control blocks the affected option. |
| **Operating fit.** Show what happens when a source is unavailable or the service times out. | Check that analysts can return to the manual queue and that a named support owner can see the failure, review logs, and roll back a change. |
| **Cost at expected use.** Price setup, integrations, usage, support, monitoring, and evaluation. | Use expected eligible volume and peak load. Compare total and incremental costs with the approved budget and the measured value. |

## Record what Finance is approving

Ask the P2P owner to record the first change to test, the comparator, the scope of any AI trial, and what evidence would justify moving forward. Have AP own routing quality and reviewer effort, Technology own integration and support evidence, Finance Controls own mandatory gates, and Finance validate cost and value. Agree thresholds and a review date before the pilot.

> **P2P recommendation.** Test clearer ownership and prevention first. Add deterministic routing where the evidence supports stable rules. Run an offline copilot comparison only for ambiguous exceptions with reliable source records. Require a demonstrated improvement over the simpler workflow and passing control tests before recommending further platform spend.

[Open the intervention and platform decision worksheet](templates/03-choose-intervention-and-platform.md)

[Next: Design the pilot and operating model](topic-04-design-pilot-and-operating-model.md)
