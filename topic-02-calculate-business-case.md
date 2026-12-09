# 2. Calculate the business case

[Back to the Playbook README](README.md) · [Back to Topic 1](topic-01-find-process-value.md) · [Open the value calculator](templates/04-first-year-value-calculator.md)

**Decision for VP Finance.** Which improvement is worth funding for a test, and what would need to be true to fund a rollout?

I’d bring the results of discovery to a working session with the P2P owner, an AP lead, Finance, and the technology and controls leads. I’d ask the AP lead what work would actually go away, Finance which costs would change, and the controls lead what still needs human review. The sponsor should leave knowing what they are being asked to fund, what they could get back, and which assumptions could reverse the decision.

The P2P figures below are synthetic USD planning inputs. Use them to follow the calculation and replace them with evidence from discovery.

## Start with the baseline and compare three options

Use the same population and period for every option. In the worked case, 10,000 invoices per month × 20% with exceptions × 20 active minutes ÷ 60 gives **about 667 hours per month**, or **8,000 hours per year**. Check whether the 20 minutes includes follow-up, rework, and any second review. Use elapsed time and overdue invoices to assess supplier impact separately.

1. **Process change.** Clarify exception ownership and standardize how cases are handled.
2. **Process change plus rules.** Add deterministic routing for exceptions with an explicit rule.
3. **Add AI to the rules option.** Suggest a route and show supporting evidence on ambiguous cases. Keep analyst confirmation in the workflow.

In this comparison, exception volume stays the same so the effect of faster handling is visible. If an intake change also prevents exceptions, model the lower exception rate and new handling time together. That captures the benefit once.

## Put time, cost, and adoption on the same footing

For each option, subtract target handling effort from baseline effort. Apply a rollout and adoption ramp to estimate the hours actually freed in year one. Then apply the share of those hours the AP owner can put to productive use. Ask the owner to name the backlog, supplier follow-up, or other work those hours would support and how they will track it.

The table uses a common illustrative ramp of **62.5%** and productive use of **60%** so the costs and performance assumptions drive the comparison. The ramp represents three months at zero improvement, three at half, and six at full improvement. Replace it with option-specific assumptions when the delivery and adoption plans are known. Setup includes integration and training. Run costs include support and monitoring, plus model usage and continuing evaluation for the AI option. Count analyst review and corrections in handling time.

| First-year estimate | Process change | Plus rules | Plus AI assistance |
|---|---:|---:|---:|
| Average active minutes per exception at full adoption | 16 | 13 | 12 |
| Hours freed after ramp | 1,000 | 1,750 | 2,000 |
| Hours put to productive use | 600 | 1,050 | 1,200 |
| Value of productive time at $60/hour | $36,000 | $63,000 | $72,000 |
| One-time setup | $20,000 | $50,000 | $80,000 |
| Annual run cost | $10,000 | $20,000 | $30,000 |
| Total first-year costs | $30,000 | $70,000 | $110,000 |
| Net economic value | +$6,000 | −$7,000 | −$38,000 |
| Net cash impact, assuming all costs are cash and no spending is reduced | −$30,000 | −$70,000 | −$110,000 |

**Capacity and cash are separate.** The rules option frees 1,750 hours, of which the base case values 1,050 as productive time. Cash savings require a change in spending, such as reducing paid overtime against an agreed baseline. If Finance validates that saving, remove the corresponding hours from the non-cash value to avoid counting them twice.

## Find the assumptions that can change the decision

For the rules option, change productive use to **30%, 60%, and 90%** while holding the other assumptions fixed. The first-year economic result moves from **−$38,500** to **−$7,000** to **+$24,500**. It breaks even at about **67% productive use** under this ramp and cost. Then test slower adoption, less time saved, and higher run cost. Do the same for each option using estimates the team can defend.

For AI, ask what improves **over rules alone**. In this example the one-minute improvement is an average across all exceptions. If only one in four exceptions is eligible, AI would need to save four net minutes per eligible case at full adoption to deliver that average. Check the eligible share and time saved in discovery, including review and correction. Under the common ramp and utilization assumptions, AI adds **$9,000 of economic value from time** against **$40,000 in extra cost**, leaving a **$31,000 incremental shortfall**. Any additional benefit, such as fewer incorrect routes or fewer invoices blocked near their due dates, needs its own measure and evidence before it enters the funding case. Keep payment authority and supplier bank-detail changes outside the test.

## Give Finance the investment view

- **First-year funding and cash.** Rules require $50,000 to implement and $20,000 to run in year one. With no spend reduction, that is $70,000 of net cash outflow. The $63,000 value of productive time is an economic benefit. The model shows no cash payback.
- **After ramp-up.** If the rules option holds at 13 minutes and 60% productive use in year two, it yields 1,680 productive hours valued at $100,800. After $20,000 in recurring costs, that is $80,800 of projected annual net economic value and $20,000 of annual net cash outflow at zero verified cash savings. Treat performance, adoption, and costs as conditions for approval.
- **What would change the AI decision?** The modeled labor benefit supports up to $9,000 of incremental first-year cost at economic break-even. At the proposed $40,000 cost, Finance needs another $31,000 of separately evidenced benefit, lower costs, or a combination. Show a year-by-year cash flow against Finance’s investment criteria if requesting a multi-year funding commitment. Update the assumptions with measured pilot effort before funding live use. See the [worked approval decision in Topic 5](topic-05-measure-value-and-decide-whether-to-scale.md#decide-what-would-earn-a-yes).

## Ask for a decision

> Start with a bounded process-change test. Ask the AP lead to show what work is removed and who will use the freed time. Keep rules in consideration if the measured results and delivery cost support them. Use an offline AI comparison for ambiguous cases only if discovery gives us reliable examples and a plausible incremental benefit. Bring the results back before committing rollout spend.

Leave the meeting with the **option to test, the budget and owner, the assumptions to validate, and the date Finance will review the evidence**. Carry the value and control requirements into the intervention and platform decision.

[Next: Choose the intervention and platform](topic-03-choose-intervention-and-platform.md)
