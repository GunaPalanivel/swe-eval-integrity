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
