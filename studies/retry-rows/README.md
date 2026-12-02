# Can retries change the measured pass fraction?

## Prediction recorded before execution

The test plan expects four cases. One passes immediately, one passes on retry,
and two fail after retries. Every execution row matters for diagnosis. The
pass fraction uses the last ordered outcome for each case under this study's
declared selection rule.

The log should contain two passes across seven rows. The case result should be
two passes across four expected cases. The replay should reject a missing case,
an unknown case and a repeated case/attempt pair. Shuffling the input rows
should leave the selected results unchanged because the attempt numbers set
the order.

The input is an invented test log and the selection rule is explicit. A runner
with a different retry or eligibility policy needs its own recorded rule.

## Observed result

Counting execution rows gives **2/7**. Selecting one terminal result per
planned case gives **2/4** for the same log. Counting rows can push the result
in either direction, depending on which outcomes are repeated.

Run `python studies/retry-rows/reproduce.py` from the repository root. It
checks the counts and selected attempt numbers against
[the saved results](results.json). The [unit tests](../../tests/test_retry_rows.py)
check selection when the latest attempt fails, shuffled input, and invalid or
incomplete case identities.
