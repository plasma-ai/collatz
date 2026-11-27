"""Rebuild rewrite constraints and check exact rational exclusion witnesses.

The JSON files are proof witnesses, not cached success statuses. Every row,
strict lower bound, multiplier, and lexicographic peeling step is rechecked.
No optimizer or saved solver status is needed for these exclusions.
"""

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import re

from .rewrites import context_constraints, need, counts, rules, value
from .constraints import residue_constraints, strategy_constraints

ROOT = Path(__file__).resolve().parents[1] / 'assets'


def inputs(label):
    if label.startswith('rank_control_'):
        _, _, base, offset = label.split('_')
        return residue_constraints(6, int(base), int(offset))[1]
    match = re.fullmatch(
        r'rank_(window|strategy|guarded|partial|residue)_(\d+)_(dynamic|rule_\d+|peel)',
        label,
    )
    need(match is not None, 'recognized mathematical template')
    kind, size, _ = match.groups()
    size = int(size)
    if kind == 'window':
        return context_constraints(size)[1]
    if kind == 'residue':
        return residue_constraints(size)[1]
    return strategy_constraints(
        size, partial=(kind == 'partial'), guarded=(kind == 'guarded')
    )[1]


def key(rule, difference):
    return rule, tuple(sorted(difference.items()))


def verify_context(record, term):
    """Check that a stored window row is an actual rule on the stated domain."""
    match = re.fullmatch(
        r'rank_(window|strategy|guarded|partial)_(\d+)_(dynamic|rule_\d+|peel)',
        record['label'],
    )
    if match is None:
        return
    domain, size, _ = match.groups()
    size = int(size)
    _, all_rules = rules()
    if domain == 'partial':
        all_rules[9] = ('D', 'ttf', 'tt')
    kind, lhs, rhs = all_rules[term['rule_id']]
    before, after = term['context']
    found = False
    for i in range(len(before) - len(lhs) + 1):
        if before[i : i + len(lhs)] != lhs:
            continue
        left, right = before[:i], before[i + len(lhs) :]
        if after != left + rhs + right:
            continue
        if (kind == 'B' and left) or (kind == 'D' and right):
            continue
        if domain != 'window' and any(s not in 'ft' for s in left + right):
            continue
        found = True
        break
    need(found, 'stored context is a literal rule instance in its domain')
    if domain == 'guarded' and kind != 'D':
        need(value(before) % 3 == 2, 'stored auxiliary context is exactly reachable')
    difference = counts(before, size)
    difference.subtract(counts(after, size))
    need(
        {s: v for s, v in difference.items() if v} == term['difference'],
        'stored context has the stated exact window row',
    )


def verify(path):
    record = json.loads(path.read_text())
    constraints = {key(r, d): d for r, d, _ in inputs(record['label'])}
    if 'levels' in record:
        need(len(constraints) == record['initial_rows'], 'initial exact context count')
        for level in record['levels']:
            weights = {s: Fraction(v) for s, v in level['weights'].items()}
            need(all(w >= 0 for w in weights.values()), 'natural weight after scaling')
            remaining = {}
            removed = 0
            for row, difference in constraints.items():
                delta = sum(
                    v * weights.get(s, Fraction(0)) for s, v in difference.items()
                )
                need(delta >= 0, 'weak on every remaining context')
                if delta > 0:
                    removed += 1
                else:
                    remaining[row] = difference
            need(
                removed == level['removed'] and removed > 0,
                'strict contexts are exactly removed',
            )
            constraints = remaining
        need(len(constraints) == record['remaining_rows'], 'exact remaining core')
    certificate = record['certificate']
    summed = Counter()
    seen = set()
    bound = Fraction(0)
    for term in certificate['terms']:
        verify_context(record, term)
        row = key(term['rule_id'], term['difference'])
        need(row in constraints, 'witness row rebuilt from an actual guarded rule')
        t = Fraction(term['multiplier'])
        need(t > 0, 'positive multiplier')
        for s, v in constraints[row].items():
            summed[s] += t * v
        seen.add(row)
        bound += t * int(term['rule_id'] in record.get('strict_ids', []))
    need(all(v <= 0 for v in summed.values()), 'nonpositive exact coefficient sum')
    if 'levels' in record:
        need(seen == set(constraints), 'every residual context has positive multiplier')
    else:
        need(bound > 0, 'strict positive lower-bound contradiction')
    need(
        {s: Fraction(v) for s, v in certificate['sum'].items()}
        == {s: v for s, v in summed.items() if v},
        'exact certificate sum',
    )
    return record


def check_all():
    names = json.loads((ROOT / 'certificates.json').read_text())
    need(
        len(names) == 72 and len(set(names)) == 72,
        'complete declared certificate family',
    )
    for name in names:
        need(Path(name).name == name, 'local input name')
        verify(ROOT / name)
    return len(names)
