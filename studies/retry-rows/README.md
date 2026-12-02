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
