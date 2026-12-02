"""Measure record correctness and input pulls on the same CSV stream."""

import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def standard(lines):
    return csv.reader(lines, strict=True)


def eager(lines):
    return iter(list(standard(lines)))


def line_reset(lines):
    for line in lines:
        yield from standard([line])


def measure(reader, lines, expected):
    consumed = 0

    def input_lines():
        nonlocal consumed
        for line in lines:
            consumed += 1
            yield line

    first = None
    records = []
    parse_error = False
    try:
        for record in reader(input_lines()):
            if first is None:
                first = consumed
            records.append(record)
    except csv.Error:
        parse_error = True
    return {'all_records_match': not parse_error and records == expected,
            'lines_before_first_record': first, 'parse_error': parse_error}


def reproduce():
    tail = [(f'log-{i}', 'ready') for i in range(1000)]
    cases = {
        'row_aligned': (['oak,"calibrated, ready"\n', 'ash,""'],
                        [['oak', 'calibrated, ready'], ['ash', '']]),
        'multiline': (['oak,"first\n', 'second"\n'] + [f'{key},{value}\n' for key, value in tail],
                      [['oak', 'first\nsecond']] + [list(record) for record in tail]),
    }
    readers = (standard, eager, line_reset)
    return {name: {reader.__name__: measure(reader, lines, expected) for reader in readers}
            for name, (lines, expected) in cases.items()}


if __name__ == '__main__':
    observed = reproduce()
    saved = json.loads((HERE / 'results.json').read_text(encoding='utf-8'))
    if observed != saved:
        raise SystemExit('observed results differ from results.json')
    print(json.dumps(observed, indent=2, sort_keys=True))
