# Can a reader produce the right output while reading too far?

## Prediction recorded before execution

The input is a stream of CSV lines. The first record contains a quoted field
with a line break. The reader should emit complete records in order. A consumer
may stop after receiving the first record.

Use the same stream with three readers. Python's `csv.reader` should parse the
first record after two lines. An eager reader should return identical records
but pull the entire stream before yielding the first. An implementation that
restarts the parser for each line should handle single-line records and reject
the valid multiline record. [Python CSV reader contract](https://docs.python.org/3.11/library/csv.html#csv.reader)

Record whether the complete values match and how many lines the reader requests
before returning the first record. This measures requests at the iterator
boundary on invented inputs. It leaves operating-system read-ahead, memory
usage and model performance unmeasured.

## Observed result

| Reader | Row-aligned control | Multiline values | Lines requested before first multiline record |
|---|---|---|---:|
| Python `csv.reader` | Correct | Correct | 2 of 1,002 |
| Eager `csv.reader` | Correct | Correct | 1,002 of 1,002 |
| Parser reset on every line | Correct | Parse error | No record emitted |

Run `python studies/input-boundaries/reproduce.py` from the repository root.
It compares the observations with [the saved results](results.json).
The [unit tests](../../tests/test_input_boundaries.py) also check that an
unfinished quoted field remains an error.

Test the standard API before attributing difficulty to record boundaries.
If a consumer needs early delivery, define the input boundary where it matters
and measure pulls there. Checking complete records alone accepts both correct
readers in this experiment.
