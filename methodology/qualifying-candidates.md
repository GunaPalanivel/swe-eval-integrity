# Qualifying a candidate before packaging

Verify the engineering claim with the smallest comparison that could change
the decision to build. Start with the consumer's actual input and output
boundary. Describe what the consumer needs to observe and which mistake would
change that observation.

| Experiment | Decision it supports |
| --- | --- |
| Try the ordinary library or a small implementation through the intended interface. | A valid solution establishes what the task already makes easy. Keep input consumption, memory and output correctness as separate measurements when the consumer needs them. [Input-boundary study](../studies/input-boundaries/README.md) |
| Compare a correct implementation with a deliberate fault on frozen cases. | A difference shows the cases detect the chosen fault. Inspect counts by behavior family before fixing the weights. Many cases in one family can dominate the score without demonstrating the intended behavior. |
| Replay an unchanged solver after changing the contract. | A score change measures how the saved solution transfers. A new solver may correctly handle the revised requirement. |
| Run a fresh solver with only the public contract, then freeze its output. | A completed failure with a reproducible counterexample can support the difficulty hypothesis. Near-full credit warrants inspecting and possibly retiring that hypothesis. Keep setup failures and ambiguous requirements separate. |

Score the exact outcome required by the evaluation. FeatureBench v1.0's lite
table reports 20% complete resolution alongside 67.2% tests passed for the
same Opus 4.5 and OpenHands configuration. A complete-solve rate alone does not
recover a partial-credit mean. [FeatureBench results](https://github.com/LiberCoders/FeatureBench/blob/main/README.md#-leaderboard)

## Test whether the evidence identifies the answer

Vary all permitted nuisance parameters when checking whether the inputs
determine the graded output within tolerance. For example, a sensor reads 12
and has an unknown additive bias between -1 and 1. The true value can be 11 or
13. Both fit the observation, and no single estimate can be within 0.5 of both.
An independent reference that picks one bias cannot justify a point target.
Collect a measurement that separates the possibilities, verify the feasible
set, or define a decision that is valid across the stated uncertainty.

Also test whether equivalent representations grade alike when the contract
allows them. Predict that all six orders of the same decimal values should
pass the inclusive cutoff below. An explicit floating-point accumulation
accepts two orders. `Decimal` accepts all six and rejects a value 0.000001
above the cutoff on the same machine.

```python
from decimal import Decimal
from itertools import permutations

def left_sum(values):
    total = 0.0
    for value in values:
        total += float(value)
    return total

orders = list(permutations(("0.1", "0.2", "0.3")))
limit = Decimal("0.6")
assert sum(left_sum(order) <= 0.6 for order in orders) == 2
assert sum(sum(map(Decimal, order)) <= limit for order in orders) == 6
assert sum(map(Decimal, ("0.1", "0.2", "0.300001"))) > limit
```

This demonstration uses exact decimal input by contract. A measurement with
physical uncertainty needs a tolerance justified by that measurement. Test
both sides of the proposed boundary and accept every stated valid alternative.

## Maintainer practices to adapt

| Public work | Practice to adapt |
| --- | --- |
| [ExpertCrowd-SWE](https://arxiv.org/html/2611.13246v1#S3.SS2) | Pin the repository state, review the engineering request before construction, and calibrate with actual model attempts. |
| [SWE-bench Pro V2](https://github.com/scaleapi/SWE-bench_Pro-os/blob/main/v2/README.md#hard-51) | Use observed failures to select hard cases. Remove ambiguous tasks. Have a second engineer implement a repaired specification blind. |
| [RE-Bench](https://arxiv.org/html/2411.15114v2#S3.SS5) | Check expert feasibility and room for improvement before interpreting model performance. |
| [Terminal-Bench 4.1](https://www.tbench.ai/news/terminal-bench-4-1) | Replay preserved outputs for a verifier-only change, as 4.1 did. For solver-facing changes, this guide calls for fresh attempts. |

These practices produce evidence for a decision. A different benchmark's
score, task inclusion decision or accepted submission does not set the bar
for another environment. Use the [exact-artifact checklist](measurement-and-evidence.md#qualify-an-exact-artifact)
when the preliminary evidence justifies full release checks.
