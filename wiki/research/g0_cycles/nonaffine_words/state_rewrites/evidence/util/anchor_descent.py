"""Test the proposed source-selected anchor normalizations, including peaks."""
import json
from fractions import Fraction as Q
from pathlib import Path
from .core import carry, det, native, phases, period, iterate
from .chainfree_family import build, balanced, coprime_balanced
OPS = [(Q(2), Q(-5)), (Q(4), Q(-3)), (Q(1, 2), Q(5, 2)), (Q(1, 4), Q(3, 4))]

def canonical(w):
    w = w[:period(w)]
    return min((w[i:] + w[:i] for i in range(len(w))))

def choices(w, only_peak=False):
    xs = phases(w)
    K = len(w)
    M = max(xs)
    out = []
    diagnostics = []
    for i, x in enumerate(xs):
        if only_peak and x != M:
            continue
        for a, b in OPS:
            z = a * x + b
            if z <= 0 or z.numerator % 2 == 0 or z.denominator % 2 == 0:
                continue
            if not z.denominator == native(w):
                raise ValueError('z.denominator == native(w)')
            end, f = iterate(z, K)
            rec = {'i': i, 'a': str(a), 'b': str(b), 'z': str(z), 'returns': end == z, 'end': str(end), 'clock': sum(f)}
            if end == z:
                f = f[:period(f)]
                if not native(f) == native(w):
                    raise ValueError('native(f) == native(w)')
                if not phases(f)[0] == z:
                    raise ValueError('phases(f)[0] == z')
                newM = max(phases(f))
                rec.update(target_word=f, target_period=len(f), target_max=str(newM), rank_down=(len(f), newM) < (len(w), M), nonconstant=len(f) > 1)
                if rec['rank_down'] and rec['nonconstant']:
                    out.append((newM, canonical(f), rec))
            diagnostics.append(rec)
    return (sorted(out, key=lambda row: (row[0], row[1])), diagnostics)

def descend(name, w, limit=30):
    steps = []
    w = canonical(w)
    for j in range(limit):
        moves, diag = choices(w)
        rec = {'j': j, 'word': w, 'period': len(w), 'A': sum(w), 'q': native(w), 'minimum': str(min(phases(w))), 'maximum': str(max(phases(w))), 'minimum_float': float(min(phases(w))), 'maximum_float': float(max(phases(w))), 'down_moves': len(moves), 'closing_moves': sum((d['returns'] for d in diag))}
        steps.append(rec)
        if not moves:
            rec['all_terminal_tests'] = diag
            return {'name': name, 'terminated': True, 'steps': steps}
        rec['selected'] = moves[0][2]
        w = moves[0][1]
    return {'name': name, 'terminated': False, 'steps': steps}
