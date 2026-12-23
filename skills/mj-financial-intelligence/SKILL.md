---
name: mj-financial-intelligence
description: Read business financial statements, reconcile profit and cash, calculate ratios, analyze working capital, review reporting assumptions, and evaluate capital-project scenarios. Use for financial literacy, management reporting, cash-flow analysis, unit economics, and capital budgeting.
compatibility: Python 3.9+ for the optional local calculator; all analytical procedures can be used without it.
metadata:
  version: "1.0.0"
---

# Financial Intelligence

## Contract

Translate financial data into understandable, verifiable business insight. Explain financial statements, measurement judgment, cash, operational tradeoffs and capital allocation. Draw on ideas from the work of Karen Berman and Joe Knight, with John Case. Recalculate numbers rather than copying examples. Historical accounting descriptions may be outdated; use the [source clarifications](references/source-clarifications.md) and verify current rules in the applicable jurisdiction. This skill supports business education and analysis; obtain qualified advice for investment, accounting, tax, legal or other binding decisions.

## 1. Establish the financial basis

Identify entity, currency, period, units (dollars, thousands, millions), consolidation scope, statement dates, reporting basis, audit status if known, and relevant definitions. Ask for missing material inputs rather than making up balances. Separate actual data, management assumptions, forecasts, and scenarios. Preserve source line items and trace calculations to them.

Examine judgments about revenue recognition, expenses versus capitalized items, accruals, allocations, bad-debt allowances, depreciation/useful lives, inventory valuation, impairment, provisions, and other estimates. Ask what assumption changed, why, how results respond, and which footnotes explain it. Financial estimates are not proof of wrongdoing. Use historical cases to understand risk indicators, not accuse a company based on one ratio.

When a report includes adjusted/non-GAAP measures, compare the official measure with the adjusted measure and inspect the bridge and rationale. A pro forma presentation may describe the historical effect of a transaction; it is not necessarily a forecast. Confirm applicable current standards before making reporting or compliance claims.

## 2. Read and reconcile the three statements

| Statement | Time basis | Main checks |
|---|---|---|
| Income | Period | Revenue, cost of sales, gross profit, operating costs, operating profit, interest, taxes, net income; compare periods and definitions |
| Balance sheet | Point in time | Assets, liabilities, equity, liquidity and maturity, receivables, inventory, PPE, goodwill, leases, and reserves |
| Cash flow | Period | Cash from operating, investing, financing; reconcile opening and closing cash, other disclosed effects |

Check `assets = liabilities + equity` using a stated rounding tolerance. Explain the effect of a transaction on profit, assets, liabilities, equity, and cash. Do not assume equity is affected only by earnings and dividends; inspect other equity changes. Differentiate net income, EBITDA, cash from operations, and free cash flow.

For indirect operating cash flow, start from the reported net income basis, add back appropriate noncash charges, reverse noncash gains, then apply working-capital changes with the correct sign (increase in operating receivables or inventory generally uses cash; increase in operating payables generally provides cash). Reconcile to reported cash flow, including other adjustments. Sales are not the same as collections; expenses are not always cash payments at the recognition date.

Build a cash forecast from opening cash, expected collection timing, payments, capex, financing, taxes and other known flows, then reconcile each period. Negative forecast cash is a funding gap, not a feasible negative bank balance absent an authorized credit facility. Test alternate timing and downside cases. A profitable business can run out of cash; a positive cash balance alone does not prove profitability.

## 3. Calculate financial ratios with explicit definitions

Use comparable periods and units; record the denominator definition. Use average balances where appropriate for period-vs-point comparisons, or explicitly state ending balances if that is the available convention. If the denominator is zero or unavailable, report undefined, not zero or a fabricated number. Negative or unusually small denominators can make some ratios misleading.

| Family | Metric | Calculation / interpretation |
|---|---|---|
| Profitability | Gross, operating, net margins | Respective profit divided by net revenue |
| Returns | ROA, ROE | Net income / average assets or equity; identify basis |
| Capital return | ROIC / ROTC | Defined operating profit after tax divided by defined invested capital; reconcile definitions |
| Leverage | Debt to equity | Specify interest-bearing debt or total liabilities; divide by equity |
| Coverage | Interest coverage | EBIT / interest expense on the same period basis |
| Liquidity | Current ratio | Current assets / current liabilities |
| Liquidity | Quick ratio | Cash + marketable short-term securities + eligible receivables, divided by current liabilities; disclose definition |
| Efficiency | DSO | Receivables / comparable credit sales × days in period; disclose total-sales proxy if needed |
| Efficiency | DII | Inventory / comparable COGS × days in period |
| Efficiency | DPO | Payables / comparable credit purchases × days in period; disclose COGS proxy if used |
| Efficiency | Inventory turns | COGS / inventory on the same basis and period |
| Efficiency | Asset turnover | Revenue / assets; disclose fixed vs total and average vs ending |
| Cash | Free cash flow | Define cash from operations less relevant cash capital expenditures; reconcile any variant |

For investors' operational dashboard, consider revenue growth, EPS (use reported basic/diluted definitions and weighted-average shares), EBITDA, free cash flow, and defined capital returns. For P/E, market cap, and book value specify share class, date, EPS period, currency; avoid obsolete figures or one universal "healthy" level. Compare with relevant industry, historical baseline, business model and operating conditions. Do not issue a trade recommendation based on these metrics.

## 4. Improve working capital and cash conversion

Distinguish total working capital (`current assets − current liabilities`) from operating working capital (define included operating assets and liabilities). Compute cash conversion cycle from DSO + DII − DPO, using consistent day and stock/flow conventions. Estimate cash release by each driver on its appropriate daily flow: receivables against credit sales, inventory against COGS, payables against credit purchases or a disclosed proxy. Do not treat cash-conversion days multiplied by daily revenue as exact working capital.

Analyze receivables aging (include all buckets, disputes, and credit risk), inventory quality and service levels, supplier terms and continuity. Protect fulfillment, supplier relationships, and fair payment obligations. Estimate incremental cash effect, cost, and risk; avoid recommending excessive inventory reductions or unilaterally delaying agreed payments. Set owners and dates for collections, inventory and payable improvements.

## 5. Evaluate a capital project

Construct incremental cash flows: initial cost including installation, transition, training and capex; operating cash flows net of relevant costs and taxes; working-capital changes; residual and terminal recovery. Keep nominal/real and tax/discount rate assumptions consistent. Compare relevant alternatives and opportunity cost; use scenario and sensitivity analysis for uncertain forecasts. For conventional equally spaced cash flows:

- Payback: time to recover investment using undiscounted cash flows; specify whether within-period interpolation is assumed. It ignores later returns and discounting.
- NPV: `sum(CF_t / (1 + rate)^t)` with the initial cash flow at time zero. A higher positive NPV at a comparable suitable discount rate is a useful decision criterion for mutually exclusive alternatives of comparable scope/horizon; handle resource constraints and unequal lives explicitly.
- IRR: rate that makes NPV zero. Nonconventional cash flows can yield multiple or absent IRRs; do not force a unique answer.
- Profitability index: present value of future net cash flows / absolute initial investment, with assumptions stated. Use it with NPV, not as a universal ranking rule for mutually exclusive investments.
- Weighted average cost of capital: `debt_weight × cost_of_debt × (1 − tax_rate) + equity_weight × cost_of_equity`; use appropriately defined capital weights and risk assumptions. A project's discount rate should fit its risk rather than blindly adding a fixed premium.
- Economic profit: `(defined return on capital − cost of capital) × invested capital`, with compatible definitions. Distinguish percentage-point spread from dollar economic profit.

Use [finance calculator](scripts/finance_metrics.py) following [calculation instructions](references/metric-notes.md) for reproducible NPV, IRR on conventional cash flows, working-capital measures and ratio calculations. Read [source clarifications](references/source-clarifications.md) before applying historical accounting descriptions or ratio conventions. Never fabricate a discount rate, market quote, or cash flow as a known fact.

## 6. Build financial intelligence in the organization

Connect each team's operations to a relevant financial metric, explain how decisions affect working capital, costs, margins and cash, and use consistent measures. Provide accessible training and a review cadence linked to actual operating improvements. Share authorized information responsibly; do not disclose confidential financial or personal data indiscriminately. Avoid metric gaming or simplified incentive targets that create hidden distortions.

## Deliverable

A reconciled financial review, ratio table, operating cash flow/working-capital improvement plan, or capital-project analysis. Include inputs and definitions, calculations, evidence, interpretation, sensitivity, missing data and actionable next checks. If data are insufficient, provide a clearly labeled worksheet and the minimum missing inputs. [Financial worksheets](references/field-templates.md).

## Further reading

This skill is an independent study guide to ideas associated with *Financial Intelligence* by Karen Berman and Joe Knight, with John Case. It does not include the book or a summary of its text, and is not affiliated with or endorsed by the author or publisher. Read the original work for the full argument and examples.

## Failure checks

| Warning sign | Correction |
|---|---|
| Profit is treated as spendable cash | Reconcile actual cash and payment timing |
| Period, currency or denominator changes across a comparison | Normalize and state assumptions, or refuse a misleading comparison |
| A ratio has a zero denominator | Mark undefined; identify missing or inappropriate inputs |
| Working capital is calculated as CCC × sales/day | Calculate from balances or separately from appropriate daily flows |
| A project NPV or IRR is copied without recalculation | Run the calculator; test the assumptions and conventions |
| A historical accounting rule is treated as current | Verify current relevant authoritative guidance |

Check the accounting equation, cash reconciliation, calculation signs, units, denominator conventions, and scenario boundaries. Report limitations. Distinguish educational analysis and binding financial recommendations.
