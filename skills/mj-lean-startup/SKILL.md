---
name: mj-lean-startup
description: Validate new products and ventures with Build-Measure-Learn experiments, minimum viable products, innovation accounting, pivot decisions, sustainable growth engines, and adaptive operations. Use for startup validation, product experiments, MVP design, growth tests, and innovation programs.
compatibility: Python 3.9+ for the optional local calculator; all analytical procedures can be used without it.
metadata:
  version: "1.0.0"
---

# The Lean Startup

## Contract

Reduce uncertainty through the smallest responsible experiments that produce validated learning about customer value and sustainable growth. Draw on ideas from Eric Ries's work. A startup is a new product or service under substantial uncertainty, whether independent or inside an established organization. Preserve the broader vision while testing the strategy and product assumptions; do not confuse activity with learning.

## 1. State the vision and riskiest assumptions

Describe the intended customers, important problem, proposed value, reachable channel, and business model. Separate known facts, reasonable hypotheses, and unsupported guesses. Identify two major hypotheses:

- **Value hypothesis:** does the product solve a real problem and are customers willing to use or pay for it?
- **Growth hypothesis:** how will new customers discover, adopt and continue using the product sustainably?

List other assumptions about feasibility, pricing, operations, and distribution, then rank by uncertainty and consequences if wrong. Choose the most consequential untested assumption rather than the easiest feature to build. Get outside the organization: use grounded interviews, direct observation, current workflows and actual behavior; avoid asking only whether someone likes the idea.

## 2. Design the Build–Measure–Learn experiment backward

Begin with what must be learned, the observation that would change the decision, then the minimum test required to observe it. Record hypothesis, participant criteria, test method, primary metric, guardrail metric, baseline/comparator, threshold, time and budget cap, and falsification condition before building. Use a relevant comparison when making causal claims; specify sample and observation limits.

Choose an MVP based on the question, not a prescribed product size:

| Test shape | Best suited to | Key limitation |
|---|---|---|
| Prototype or demonstration video | Comprehension, interest, workflow feedback | Interest is not purchase or sustained use |
| Landing-page / signup test | Message, initial intent, channel reach | Clearly describe availability; signup alone is weak evidence |
| Concierge/manual service | Whether the solution creates real value | Manual work may not scale economically |
| Simulated backend | Interaction and service demand before automation | Disclose material realities, protect data and deliver promised service |
| Small working product | Actual adoption, repeated use, payment and costs | Limit scope without sacrificing essential reliability, privacy or safety |

Do not sell or simulate a product deceptively. Define what is live, what is a concept, and how participants are protected. Do not compromise accessibility, security, safety, or contractual requirements for speed. Ship or spend only with appropriate authorization.

## 3. Measure with innovation accounting

Follow the three learning milestones: establish a baseline using a real test, tune the engine by making attributable changes, then choose to pivot or persevere when evidence warrants. Use actionable, accessible and auditable metrics. Track cohorts over comparable periods, not cumulative totals in isolation. Capture population, denominator, time window, source, baseline, and uncertainty. When data are sparse, report the observations and avoid overstating results.

For a product funnel, identify exposure, activation, meaningful use, retention, payment and referral as appropriate. For an experiment, compare the specified metric and guardrails, check data quality, selection bias, and confounders, and consider whether the tested population represents the intended market. Do not present a positive aggregate change as proof of causation.

Use a work board that distinguishes backlog, building, completed and validated. Restrict work in progress; completed features without learning may still be waste. The output of an experiment is a documented decision, not just release of a feature.

## 4. Decide pivot or persevere

Schedule a decision review. Compare observations with predefined thresholds and check whether failure reflects the hypothesis, execution, measurement, or a different audience. Preserve validated learning. Options: persevere, tune, pivot, run a decisive follow-up test, or stop. Estimate runway in cash terms and in realistic remaining learning cycles; distinguish a plan from a guarantee.

If a pivot is warranted, specify which fundamental hypothesis changes:

1. Zoom-in: one feature becomes the product.
2. Zoom-out: the existing product becomes part of a larger offer.
3. Customer segment: the same solution addresses another audience.
4. Customer need: a better-understood customer has a different priority.
5. Platform: change between application and platform.
6. Business architecture: change the margin/volume model.
7. Value capture: change how the business earns revenue.
8. Growth engine: change the primary growth mechanism.
9. Channel: change how customers reach the product.
10. Technology: change delivery technology while keeping the customer need.

State what remains constant, the new hypothesis, cost, and next decisive experiment. A pivot is a strategic change, not a euphemism for every feature adjustment.

## 5. Choose the growth engine and prove the economics

| Engine | Mechanism | Metrics and guardrails |
|---|---|---|
| Sticky | Retain customers and acquire new ones | Same-period acquisition and churn on a defined starting base, cohort retention, customer satisfaction |
| Viral | Existing usage leads to measurable new users | Accepted/activated referrals per relevant user generation, conversion, cycle time, churn |
| Paid | Reinvest actual customer contribution into acquisition | Attributable acquisition cost, lifetime contribution after relevant costs, payback period, cash timing |

Choose the main engine consistent with the product and evidence. Define customer, time and cost boundaries. Viral coefficient above one does not guarantee endless exponential growth; market saturation, churn, overlap, and generation time matter. Paid growth requires contribution after relevant costs, not gross revenue minus ad spend. For a numeric check, use [the growth calculator](scripts/growth_metrics.py) with the documented inputs in [metric notes](references/metric-notes.md), only when the required data are available.

## 6. Accelerate safely and build an adaptive organization

Use smaller batches where they shorten feedback and reduce rework; quantify setup, handoff, deployment, and failure costs. Establish appropriate automated checks, monitoring, rollback and quality controls. Avoid increasing batch size to conceal problems. Limit simultaneous unvalidated work.

For a failure, run Five Whys: establish facts, ask why across the causal chain, verify each link, identify system causes, and invest in prevention proportionate to risk and frequency. Avoid blame or assuming exactly five questions are always necessary. Assign an owner and verify that the change works.

For corporate innovation, propose a bounded sandbox with secure resources, delegated authority, personal accountability, time/budget/exposure limits, required safeguards, standard outcome measures, and escalation/stop conditions. Expand only when supported by evidence. Define reintegration with the parent operation and accountability for ongoing product performance.

## Deliverable

An experiment brief, MVP plan, metric definition, learning report, pivot decision, growth model or innovation operating design, depending on the user's request. Use [the experiment and decision worksheets](references/field-templates.md). For each deliverable state what is observed, what remains a hypothesis, and what action the evidence supports.

## Further reading

This skill is an independent study guide to ideas associated with *The Lean Startup* by Eric Ries. It does not include the book or a summary of its text, and is not affiliated with or endorsed by the author or publisher. Read the original work for the full argument and examples.

## Failure checks

| Warning sign | Correction |
|---|---|
| A feature is built before the hypothesis is stated | Define decision, measure, threshold, then test |
| Only vanity totals or stated enthusiasm are offered | Use behavioral data, cohorts and defined denominators |
| A paid engine uses gross revenue as lifetime value | Use relevant contribution and acquisition-cost boundaries |
| No one knows when to pivot | Set an evidence threshold and review date |
| A failed test becomes blame | Verify causal links and invest in process improvement |
| MVP compromises critical quality or consent | Reduce scope while preserving essential safeguards |

Verify test feasibility, honest participant treatment, primary metric definitions, reproducible calculations, and an explicit next decision. Never promise that an experiment will succeed.
