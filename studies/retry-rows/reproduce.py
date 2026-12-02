"""Reconcile one terminal outcome per case in a retrying test log."""

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def terminal_cases(expected, rows):
    selected = {}
    seen = set()
    for case, attempt, passed in rows:
        if case not in expected:
            raise ValueError(f'unknown case {case}')
        if type(attempt) is not int or attempt < 1 or type(passed) is not bool:
            raise ValueError(f'invalid row for {case}')
        if (case, attempt) in seen:
            raise ValueError(f'duplicate attempt {attempt} for {case}')
        seen.add((case, attempt))
        if case not in selected or attempt > selected[case][0]:
            selected[case] = (attempt, passed)
    missing = expected - selected.keys()
    if missing:
        raise ValueError(f'missing cases: {sorted(missing)}')
    return selected


def reproduce():
    cases = {'lark', 'wren', 'robin', 'jay'}
    rows = [('lark', 1, True), ('wren', 1, False), ('robin', 1, False),
            ('jay', 1, False), ('wren', 2, True), ('robin', 2, False), ('jay', 2, False)]
    selected = terminal_cases(cases, rows)
    return {
        'raw_rows': {'passed': sum(passed for _, _, passed in rows), 'total': len(rows)},
        'selected_cases': {'passed': sum(passed for _, passed in selected.values()),
                           'total': len(cases)},
        'terminal_outcomes': {case: {'attempt': attempt, 'passed': passed}
                              for case, (attempt, passed) in selected.items()},
    }


if __name__ == '__main__':
    observed = reproduce()
    saved = json.loads((HERE / 'results.json').read_text(encoding='utf-8'))
    if observed != saved:
        raise SystemExit('observed results differ from results.json')
    print(json.dumps(observed, indent=2, sort_keys=True))
