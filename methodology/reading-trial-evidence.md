# What can you conclude from a stopped run?

A trajectory answers what an agent did. A scorer records how a particular
artifact performed. Before attributing a score to an approach, match the
task revision, agent role, attempt ID and final artifact to the grading
record. If only the task name matches, keep the observation and the score
separate. A run that searched for a shortcut answers a different question
from a run instructed to solve the problem.

| Evidence in hand | Decision it supports | Evidence still needed |
|---|---|---|
| A solver describes a simpler method and reports many successful self-tests | Try that method as a baseline. | Freeze its output and run the independent grader on the same revision. Self-test counts do not establish coverage. |
| A deliberately incomplete implementation earns partial credit | The scoring rule admits that particular result. | Fresh public-only solves measure how often agents actually produce it. |
| A completed patch comes with an agent error | Replay the recovered artifact and record its behavior. | Keep the execution error alongside the replay. Only the original eligibility rule determines whether the attempt counts. |
| A short screen stops the evaluation | Record the observed attempts, the actual stopping rule and the downstream stages that ran. | With a fixed population and bounded rewards, compute the possible final range. A skipped stage supplies no measurements. |
| Two reference runs on identical inputs have different scores | Inspect the first differing case and output component before interpreting agent performance. | Save both outputs, reproduce the difference and check a correct alternative before changing a tolerance. |

## Reviewing a benchmark port

1. Freeze one output before changing the grader. Score that output with both
   rules. A binary failure can cover anything from a completely broken program
   to one missed requirement. A source pass rate alone cannot recover the
   target mean.
2. Exercise a valid alternative through the normal application entry point.
   Recheck the untouched application after an adapter change. An adapter that
   starts accepting a normal initialization sequence can change many case
   outcomes even when the application bytes stay identical.
3. Follow the solver-facing instructions through the documents they link. Run
   their commands from the installed environment on both the untouched and
   repaired program. A missing path measures a packaging defect.
4. Keep one eligible observation per planned slot under the stated policy.
   Preserve the original interrupted attempt and any replacement as separate
   execution records. If the join is uncertain, leave it unresolved.
5. Compare a straightforward implementation and an independent public-only solve.
   Freeze each before grading. Agreement between the reference and a known
   weak variant establishes a property of those controls. A fresh solve can
   challenge the proposed difficulty mechanism directly.

## Choosing the next experiment

When a solver finishes easily, read its final changes alongside its last
self-check. If it used a simpler algorithm, run that implementation on an
unseen input where the simple and proposed methods predict different outputs.
Varying input values within the same operating regime can leave both methods
equally accurate. Accept the simpler method wherever it meets the contract.
If only a dashboard verdict survives, record the outcome and leave the
explanation open until a matching implementation or trajectory is recovered.

For a candidate that looks difficult, give a fresh solver the public inputs,
record its model, effort, tools and stopping condition, and freeze its work
before grading. Diagnose the first consequential miss with a small input on
which two plausible implementations disagree. A mismatch caused by setup,
unstated precision or an ambiguous requirement calls for a validity repair.
A completed solution that passes merits recording even when it overturns the
difficulty prediction.

The [early-stop replay](../studies/early-stop-bounds/README.md) demonstrates
one of these decisions with public inputs. The other rows are review guidance.
They provide no estimate of a model's solve rate or any operator's acceptance rate.
