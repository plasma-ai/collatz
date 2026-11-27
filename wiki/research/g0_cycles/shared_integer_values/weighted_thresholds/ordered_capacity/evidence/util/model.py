"""Exact transported cylinders and their least ordered integer assignment."""

from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
THRESHOLDS = EVIDENCE.parents[1]


def need(condition, label):
    """Keep mathematical guards active under optimized Python."""
    if not condition:
        raise ValueError(label)


def load_module(name, path):
    spec = spec_from_file_location(name, path)
    need(spec is not None and spec.loader is not None, 'local evidence module')
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


closure = load_module(
    'ordered_capacity_closure', THRESHOLDS / 'evidence/util/closure_checks.py'
)
residue = closure.residue


def prepare(word, multiplier=3, offset=1):
    """Reconstruct and rotate a simple positive cycle to a record phase."""
    need(word and all(type(e) is int and e > 0 for e in word), 'positive word')
    phase = closure.height_phases(word, multiplier)[0]
    word = word[phase:] + word[:phase]
    size, total = len(word), sum(word)
    denominator = (1 << total) - multiplier**size
    need(denominator > 0 and offset > 0, 'positive contracting forcing')
    rows = closure.affine(word, multiplier, offset)
    a, b, s = rows[-1]
    first = value = multiplier * b + offset * (1 << s)
    numerators = []
    for exponent in word:
        numerators.append(value)
        value, remainder = divmod(
            multiplier * value + offset * denominator, 1 << exponent
        )
        need(remainder == 0 and value % 2 == 1, 'literal rational odd row')
    need(value == first and len(set(numerators)) == size, 'simple closed cycle')
    need(min(numerators) >= denominator, 'positive source at least one')
    order = sorted(range(size), key=numerators.__getitem__)
    height_num = offset * size * (1 << total)
    height_den = multiplier * denominator
    need(denominator * height_num > first * height_den, 'strict record height')
    budget = 0
    while (1 << budget) * height_den < height_num:
        budget += 1
    return dict(
        word=word,
        rows=rows,
        numerators=numerators,
        order=order,
        denominator=denominator,
        height_num=height_num,
        height_den=height_den,
        budget=budget + 2,
        rotation=phase,
        multiplier=multiplier,
        offset=offset,
    )


def cylinder(data, phase, forward, backward):
    """Return inclusive integer bounds for the half-open real interval."""
    a, b, s = data['rows'][phase]
    hn, hd = data['height_num'], data['height_den']
    lower = (a + b + (1 << s) - 1) >> s
    upper = (a * hn + hd * b - 1) // (hd << s)
    r, modulus = residue(
        data['word'], phase, forward, backward, data['multiplier'], data['offset']
    )
    least = r + modulus * ((lower - r + modulus - 1) // modulus)
    return dict(
        lower=lower,
        upper=upper,
        residue=r,
        modulus=modulus,
        least=least,
        count=max(0, (upper - least) // modulus + 1),
    )


def scan(data, forward, backward, complete=False):
    """Greedy feasibility, with early rejection unless a full list is wanted."""
    previous, failure = None, None
    assignment = [0] * len(data['word'])
    for rank, phase in enumerate(data['order']):
        cell = cylinder(data, phase, forward, backward)
        lower = max(cell['lower'], 1 if previous is None else previous + 2)
        r, modulus = cell['residue'], cell['modulus']
        chosen = r + modulus * ((lower - r + modulus - 1) // modulus)
        if chosen > cell['upper'] and failure is None:
            failure = dict(rank=rank, phase=phase, previous=previous, chosen=chosen)
            if not complete:
                break
        assignment[phase], previous = chosen, chosen
    return dict(feasible=failure is None, failure=failure, assignment=assignment)


def actual_cycle(seed, multiplier, offset):
    values, word, value = [], [], seed
    while value not in values:
        need(len(values) < 10000, 'control must return')
        values.append(value)
        raw = multiplier * value + offset
        need(raw > 0 and raw % 2 == 0, 'control positive even numerator')
        exponent = (raw & -raw).bit_length() - 1
        word.append(exponent)
        value = raw >> exponent
    need(value == seed, 'control seed is periodic')
    return values, word


def rational_values(word):
    values, q = closure.cycle(word)
    need(len(set(values)) == len(word), 'simple rational source')
    return [F(n, q) for n in values]


def prefix_class(word):
    carry = total = 0
    for exponent in word:
        carry = 3 * carry + (1 << total)
        total += exponent
    modulus = 1 << (total + 1)
    return ((1 << total) - carry) * pow(3 ** len(word), -1, modulus) % modulus, modulus


def first_empty_prefix(word, values, limit=24):
    lower = -((-min(values).numerator) // min(values).denominator)
    upper = max(values).numerator // max(values).denominator
    for depth in range(1, limit + 1):
        for phase in range(len(word)):
            block = [word[(phase + j) % len(word)] for j in range(depth)]
            r, modulus = prefix_class(block)
            capacity = (upper - r) // modulus - (lower - 1 - r) // modulus
            if capacity == 0:
                return dict(
                    depth=depth, phase=phase, residue=r, modulus=modulus,
                    lower=lower, upper=upper,
                )
    raise ValueError('no empty prefix class in the declared finite domain')
