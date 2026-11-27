"""Exact arithmetic checks for complete return cells; author evidence."""

from __future__ import annotations

from fractions import Fraction as F

from .checks import require
from .exact import middle_residue, orbit
from .fast import source


def core(word):
    w, ns, d, ls, order, anchor = source(word)
    k, a = (len(w), sum(w))
    delta = 2**a - 3**k
    rmax = max(ls)
    j = min((i for i, l in enumerate(ls) if l == rmax), key=ns.__getitem__)
    rw = w[j:] + w[:j]
    rl = ls[j:] + ls[:j]
    r = 0
    while 3 * delta * 2**r <= 4 * k * 2**a:
        r += 1
    hi = 0
    full = 0
    pref = 0
    kept = 0
    for e, l in zip(rw, rl):
        term = 1 << pref
        full = 3 * full + term
        hi *= 3
        if l >= rmax - r:
            hi += term
            kept += 1
        pref += e
    require(F(full, delta) == F(ns[j], d), 'F(full, delta) == F(ns[j], d)')
    tau = F(k * 2**a, 3 * delta * 2**r)
    tail = F(full - hi, delta)
    require(0 <= tail < tau < F(1, 4), '0 <= tail < tau < F(1, 4)')
    candidate = hi // delta + 1
    nonempty = kept < k
    admitted = nonempty and F(candidate) - F(hi, delta) < tau
    ell = 0
    while 3**ell <= k:
        ell += 1
    residue, modulus = middle_residue(rw[-ell:], [])
    residue_pass = candidate % modulus == residue
    return {
        'K': k,
        'A': a,
        'range': rmax,
        'r': r,
        'kept': kept,
        'omitted': k - kept,
        'candidate': candidate,
        'minimum_floor': full // delta,
        'bound_lt_quarter': tau < F(1, 4),
        'tail_positive': tail > 0,
        'candidate_admitted': admitted,
        'length': ell,
        'residue': residue,
        'modulus': modulus,
        'residue_pass': residue_pass,
        'word': rw,
        'min_phase': j,
        'core_fractional_numerator': hi % delta,
        'denominator_unreduced': delta,
        'tail_numerator': full - hi,
    }


def general_control(mult, sign, word, r):
    xs, delta, carry = orbit(word, mult, sign)
    k, a = (len(word), sum(word))
    pref = 0
    ls = []
    for j, e in enumerate(word):
        ls.append(pref - j * a // k)
        pref += e
    shift = -min(ls)
    ls = [l + shift for l in ls]
    rmax = max(ls)
    j = ls.index(rmax)
    w = word[j:] + word[:j]
    ll = ls[j:] + ls[:j]
    hi = 0
    full = 0
    pref = 0
    for e, l in zip(w, ll):
        full = mult * full + sign * (1 << pref)
        hi = mult * hi + (sign * (1 << pref) if l >= rmax - r else 0)
        pref += e
    target = F(full, delta)
    cc = F(hi, delta)
    symmetric_defect = F(abs(2**a - mult**k), max(2**a, mult**k))
    tau = F(k, mult * 2**r) / symmetric_defect
    require(
        target == xs[j] and 0 <= target - cc < tau,
        'target == xs[j] and 0 <= target - cc < tau',
    )
    if all((x.denominator == 1 for x in xs)) and 0 < target - cc and (tau < 1):
        require(target == hi // delta + 1, 'target == hi // delta + 1')
    return (mult, sign, list(map(str, xs)), r, str(target), str(cc), str(tau))
