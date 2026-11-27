"""Reconstruct the complete retained layered family and its exact strip widths."""
from __future__ import annotations

import json
import sys
from fractions import Fraction as F
from pathlib import Path

WIKI = Path(__file__).resolve().parents[7]
UTIL = WIKI / 'theory/g0_cycles/L2466_layered_exit_redistribution/evidence/util'
sys.path.insert(0, str(UTIL))
from layered_split import HIGH_WORD, solve_layers
from exit_split import nums


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def row_labels(e, f):
    h = [0]
    for a, b in zip(e[:-1], f[:-1]):
        h.append(h[-1] + b - a)
    require(sum(e) == sum(f), 'same exponent total')
    lo = min(h)
    return tuple(t - lo for t in h)


def corridor(e, f, multiplier=3, forcing=None):
    from math import gcd
    ns, delta = nums(e, multiplier)
    nt, other_delta = nums(f, multiplier)
    require(delta == other_delta, 'same conductor')
    g = gcd(ns[0], delta)
    if forcing is None:
        forcing = delta // g
    xs = [F(forcing*n, delta) for n in ns]
    ys = [F(forcing*n, delta) for n in nt]
    require(all(x.denominator == y.denominator == 1 for x, y in zip(xs, ys)), 'actual integer source and target')
    require(all(x > 0 and y > 0 for x, y in zip(xs, ys)), 'positive rows')
    h = row_labels(e, f)
    qs = [(1 << z)*y for z, y in zip(h, ys)]
    n = len(e)
    for i in range(n):
        require((1 << e[i])*xs[(i+1)%n] - multiplier*xs[i] == forcing, 'source row')
        require((1 << f[i])*ys[(i+1)%n] - multiplier*ys[i] == forcing, 'target row')
        require((1 << e[i])*qs[(i+1)%n] - multiplier*qs[i] == forcing*(1 << h[i]), 'lifted forcing')
    lower = max(q/x for q, x in zip(qs, xs))
    upper_unit = min((q+1)/x for q, x in zip(qs, xs))
    upper_forcing = min((q+abs(forcing))/x for q, x in zip(qs, xs))
    radius = max(lower*x-q for q, x in zip(qs, xs))
    centered = None
    # A common intercept is the first repair. Range of q-lambda*x is
    # convex and piecewise linear; its finite minimum is at a pair crossing
    # (or the common-value case lambda=0).
    candidates = {F(0)}
    for i in range(n):
        for j in range(i):
            if xs[i] != xs[j]:
                candidates.add((qs[i]-qs[j])/(xs[i]-xs[j]))
    for slope in candidates:
        if slope < 0:
            continue
        r = [q-slope*x for q, x in zip(qs, xs)]
        width = max(r)-min(r)
        if centered is None or (width, slope) < (centered[0], centered[1]):
            centered = (width, slope, min(r), max(r))
    return dict(source=list(e), target=list(f), h=h, forcing=forcing,
                source_min=min(xs), target_min=min(ys), source_max=max(xs), target_max=max(ys),
                lifted=qs, source_states=xs,
                lower=lower, upper_unit=upper_unit, upper_forcing=upper_forcing,
                unit_floor=lower < upper_unit,
                forcing_floor=lower < upper_forcing,
                forcing_scaled_radius=radius/abs(forcing),
                centered_width=centered[0], centered_scaled_width=centered[0]/abs(forcing),
                centered_slope=centered[1], centered_intercepts=centered[2:])


def encode(x):
    if isinstance(x, F):
        return str(x)
    raise TypeError(type(x).__name__)


def run():
    data = solve_layers(HIGH_WORD, H=2)
    require(data['admitted'] == 293 and data['covered'] == 12489900, 'complete retained calibration')
    e = tuple(data['word'])
    results = [corridor(e, tuple(m['word'])) for m in data['matches']]
    require(len(results) == 293, 'every admitted target checked')
    best_radial = min(results, key=lambda z: z['forcing_scaled_radius'])
    best_centered = min(results, key=lambda z: z['centered_scaled_width'])
    controls = [
        corridor((1, 3, 3), (1, 1, 5), 5, 1),
        corridor((1, 3, 3), (1, 5, 1), 5, 1),
        corridor((1, 2), (1, 2), 3, -1),
        corridor((1, 1, 1, 2, 1, 1, 4), (1, 1, 1, 2, 1, 1, 4), 3, -1),
        corridor((1, 1, 5), (1, 1, 5), 5, 1),
        corridor((2,), (2,), 3, 1),
    ]
    payload = dict(source=e, admitted=293, covered=data['covered'],
                   unit_floor=sum(z['unit_floor'] for z in results),
                   forcing_floor=sum(z['forcing_floor'] for z in results),
                   unit_centered=sum(z['centered_width'] < 1 for z in results),
                   forcing_centered=sum(z['centered_scaled_width'] < 1 for z in results),
                   best_radial=best_radial, best_centered=best_centered,
                   controls=controls, targets=results)
    return payload
