# Calculator conventions

The optional calculator uses standard-library Python 3.9 or later. From the skill directory, run:

```sh
python3 scripts/finance_metrics.py --input input.json
```

Input can also be supplied through stdin. Output is JSON, errors exit with code 2. No network or file modifications are performed. Preserve full precision during calculations; round for presentation only. `null` means undefined or not established, never zero.

## Capital project

```json
{"operation":"capital","cash_flows":[-3000,1310,1310,1310],"discount_rate":0.09}
```

Cash flows are equally spaced, beginning at time zero; subsequent flows occur at period end. Rate is a decimal per period. Output includes NPV, profitability index, conventional IRR or `null`, and the first end period with undiscounted recovery. For interpolated payback, explicitly assume smooth within-period flows and report that convention separately. For irregular timing, nonconventional flows, different project lives, or material tax assumptions, use a suitable model and validate its assumptions; this calculator does not solve those cases.

## Ratios

```json
{"operation":"ratios","revenue":100000,"gross_profit":40000,"ebit":15000,"net_income":10000,"assets_basis":80000,"equity_basis":50000,"debt_basis":30000,"interest_expense":2000,"current_assets":45000,"current_liabilities":25000,"quick_assets":30000,"cogs":60000,"inventory_basis":15000}
```

The `_basis` fields must use a stated convention (average or ending balances; debt or total liabilities). `quick_assets` must be calculated consistently. Use the same currency and period. Margin/return outputs are decimals; convert to percent only for display. A zero denominator returns `null` and missing inputs are listed rather than guessed.

## Working capital

```json
{"operation":"working-capital","period_days":365,"receivables_basis":10000,"inventory_basis":20000,"payables_basis":8000,"credit_sales_or_proxy":100000,"cogs":60000,"credit_purchases_or_proxy":60000,"current_assets":45000,"current_liabilities":25000}
```

All flow denominators must cover the same declared period. State if total sales or COGS is used as a proxy. Cash-per-day effects are linear approximations at fixed activity; a real intervention may change volume, margin, quality, terms or risk. Operating working capital subset in this calculator is receivables + inventory − payables; total working capital adds all current assets and liabilities when supplied.
