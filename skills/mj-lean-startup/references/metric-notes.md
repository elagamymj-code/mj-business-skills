# Growth calculator conventions

Run from the skill directory using Python 3.9 or later:

```sh
python3 scripts/growth_metrics.py --input input.json
```

No network or file mutations. Input and output are JSON; invalid inputs exit with code 2. Null means undefined. All examples are hypothetical.

```json
{"engine":"sticky","starting_customers":100,"new_customers":20,"lost_starting_customers":8}
```

Use a common time window and starting cohort; separately account for churn among newly acquired users before asserting the ending count.

```json
{"engine":"viral","eligible_referrers":100,"attributable_activated_referrals":45}
```

Count distinct activated referrals attributed to a defined group and generation or observation window. Coefficient alone is not speed or predicted growth.

```json
{"engine":"paid","attributable_acquisition_cost":3500,"acquired_customers":50,"estimated_lifetime_contribution_per_customer":120}
```

Customer lifetime contribution includes relevant cost of serving/fulfilling the customer over the defined life, before acquisition cost. State the assumptions, cohort, cost boundaries, and period; test payback and cash needs separately. For observed losses or negative contribution, explain the economics directly rather than coercing them into this nonnegative illustrative calculator.
