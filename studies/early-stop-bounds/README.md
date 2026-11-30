# Can a stopped evaluation establish a result?

A reviewer receives the first four outputs of a planned six-attempt experiment.
Each output satisfies three of four equally weighted requirements. Two slots
have no output. How much can the reviewer say about the *planned* mean?

## Prediction recorded before the replay

| Scoring rule | Lowest possible final mean | Highest possible final mean |
|---|---:|---:|
| Full credit requires all four requirements | 0 | 1/3 |
| Each requirement earns one quarter | 1/2 | 5/6 |

Suppose a decision depends on whether the final mean exceeds 2/5. These
intervals predict opposite decisions even before the two missing attempts
finish. Neither rule supplies the exact six-attempt mean. Replacing a missing
attempt with a completed zero should narrow the interval.

These are independently chosen, synthetic inputs. The experiment will enumerate
every possible completion and compare its extrema with the bounds. It measures
the effect of the scoring rule and stopping point on the same outputs. It
cannot estimate how frequently an agent will produce those outputs.

## Replay and observed result

Run `python studies/early-stop-bounds/reproduce.py` from the repository root.
The replay enumerates the 25 possible pairs of remaining requirement counts.
Their smallest and largest six-attempt means agree with both predictions.
[Saved results](results.json)

For a fixed population, sum the points observed so far. Divide by the total
possible points across *all planned slots* for the lower bound. For the upper
bound, add the maximum available points in each open slot before dividing.
These are attainable endpoints under the assumptions above. They are not a
confidence interval for future agents.

The example assumes the eligible observations have already been identified.
A real evaluator must reconcile retries and exclusions before applying it.
