# First-year transformation value calculator

[Back to the Playbook README](../README.md) · [Back to Topic 2](../topic-02-calculate-business-case.md)

Compare one intervention with a defined baseline. The prefilled numbers are synthetic and reproduce the rules-based option in the P2P case. Use one currency throughout. The prefilled amounts use illustrative US dollars (USD).

## Copy the calculator

Paste the tab-separated block into cell A1 of a blank sheet. Columns B–D are three scenarios for the **same intervention**. Duplicate the sheet for each alternative and use the same baseline, scope and time horizon. Rows 2–15 are inputs. Format B4:D5 and B8:D9 as percentages if helpful. A different process can use the same structure by defining its work item and the share that requires handling.

```tsv
Metric	Downside	Base	Upside
Months in period	12	12	12
Monthly work items	10000	10000	10000
Baseline share needing handling	20%	20%	20%
Target share needing handling	20%	20%	20%
Baseline active minutes per handled item	20	20	20
Target active minutes per handled item	13	13	13
Effective share of period at target improvement	62.5%	62.5%	62.5%
Productive use of released hours	30%	60%	90%
Loaded labor cost per hour	60	60	60
Released hours already counted in cash benefit	0	0	0
Cash benefit in period	0	0	0
One-time economic cost in period	50000	50000	50000
Recurring economic cost in period	20000	20000	20000
Cash outflow in period	70000	70000	70000
Baseline effort in hours	=B2*B3*B4*B6/60	=C2*C3*C4*C6/60	=D2*D3*D4*D6/60
Target effort in hours at full performance	=B2*B3*B5*B7/60	=C2*C3*C5*C7/60	=D2*D3*D5*D7/60
Released hours after ramp (negative means added effort)	=(B16-B17)*B8	=(C16-C17)*C8	=(D16-D17)*D8
Productively redeployed non-cash hours	=(MAX(0,B18)-B11)*B9	=(MAX(0,C18)-C11)*C9	=(MAX(0,D18)-D11)*D9
Non-cash labor value (negative means added effort cost)	=(B19+MIN(0,B18))*B10	=(C19+MIN(0,C18))*C10	=(D19+MIN(0,D18))*D10
Total economic cost	=B13+B14	=C13+C14	=D13+D14
Net economic value estimate	=B20+B12-B21	=C20+C12-C21	=D20+D12-D21
Net cash impact estimate	=B12-B15	=C12-C15	=D12-D15
```

## Record quality, risk and adoption alongside the estimate

| Measure | Baseline and source | Downside / base / upside assumption | Evidence or guardrail | Owner |
|---|---|---|---|---|
| Quality and rework | | | | |
| Risk exposure and control performance | | | | |
| Adoption and training effort | | | | |
| Service or employee outcome | | | | |

Use the ramp input to reflect the expected pace of adoption and full performance. Include training and implementation in one-time costs. Include support, monitoring and ongoing review in recurring costs where they are not already reflected in handling time. Compare the nonfinancial measures alongside the financial estimates and agree which control thresholds every scenario must meet.

## Use the outputs in a decision

- Measure **active handling** separately from elapsed time. Include review, overrides and rework in the effort estimate. If prevention reduces the share of items needing handling, enter the lower share in row 5. The effort comparison already captures the combined effect of prevention and faster handling.
- Enter the ramp as the average share of full improvement over the period. Three months at zero, three at half and six at full improvement give 62.5%. Include adoption here if the ramp already incorporates it. Productive use in row 9 measures what the team does with the time actually freed.
- Enter cash benefits only with a documented spending mechanism and label whether the figure is projected or validated. Subtract the released hours behind any labor cash benefit in row 11 before valuing the remaining hours. Row 11 must be between zero and released hours, or zero when effort increases. Record cash outflows in row 15 as the cash portion of economic costs. Count added effort once, either through row 20 or through the cost inputs.
- Keep service, quality, employee workload and control outcomes in your benefits register. Compare those measures alongside the financial estimates. Record the owner and evidence for each material assumption.

For the example inputs, all three scenarios release **1,750 hours** during year one. Productive use is **525 / 1,050 / 1,575 hours**. Net economic value is **−$38,500 / −$7,000 / +$24,500**. Net cash impact is **−$70,000** in every scenario because this example assumes zero cash benefit and $70,000 in cash outflows. These are projections.
