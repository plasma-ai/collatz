#!/usr/bin/env python3
"""Evidence for L38 (schema-v2 reduction).

The theorem is paper-side (_proof.md); what a machine can check is the
finite instantiation of a schema-v2 certificate: exact partition,
symbol legibility along class-determined paths, bounded firing of the
stopping rule, and the fired window's exact margin obligation with its
rational threshold. This harness re-authors that checker standalone
and exercises it on existential witnesses and rejection witnesses.

Notation: for odd m, t(m) = v2(m+1); Syr(n) = (a*n+b)/2^{v(n)} with
v(n) = v2(a*n+b); the Collatz case is (a,b) = (3,1). A certificate
instantiation carries a gauge table g (t -> positive rational; None
means the constant gauge), one global margin q in (0,1), residue
classes {r mod 2^d}, a stopping rule reading only (t,v)-symbol
prefixes, a firing bound B, and a partial flag (True means the
remaining classes are closed by named paper-side families).

What this checks
----------------
1. Acceptance, toy map: on the strictly-descending map (1,1)
   (Syr_(1,1)(n) = (n+1)/2^v < n for odd n > 1), a partial
   certificate with rule "stop after 1 block", q = 3/4, and five
   classes of depths 4..6 is accepted with base-case bound 2.
2. Acceptance, Collatz: on (3,1), the t-gauge obligation on the
   t = 2 spine class 3 mod 8 -- Phi(n) = n * g(t(n)), g(1) = 1,
   g(2) = 2 -- contracts at q = 9/10 with exact inclusive
   threshold 2 (a real single-class partial certificate).
3. Rejection, partition: the leg-2 certificate without the partial
   flag is rejected -- one class does not cover the odd residues.
4. Rejection, legibility: a class with all-ones residue (7 mod 8)
   leaves its own t undetermined at class depth; the checker rejects
   with the start-t witness rather than relying on an unread gauge.
5. Cross-validation against real orbits: for both accepted
   certificates, every class member n in range follows the
   class-determined symbol path exactly (same valuations, same
   t-values, rule fires at the same length), and the fired window's
   obligation Syr^L(n) * g(t_end) <= q * n * g(t_start) holds
   numerically for every member at or above the reported threshold
   (inclusive), with exact rationals.
6. Mutation falsifiability: the leg-5 scan MUST catch (A) a
   corrupted affine composition (predicted endpoint shifted by 1)
   and (B) a margin q lowered below the exact bound (9/10 -> 1/2 on
   the spine class) -- proving the scan detects a false window and a
   false margin. Additional rejection mutations: (C) a gauge table
   missing a t-value the window reads; (D) overlapping classes are
   rejected by the partition check; (E) q >= 1 is rejected outright.

Exact integer/rational arithmetic only. Deterministic. Exit 0 iff all
checks pass.

Runtime: ~0.05 s (--quick), ~0.3 s (default = full).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

COLLATZ = (3, 1)


def v2(n: Any) -> Any:
    """2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v2(0) undefined')
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def t_of(m: Any) -> Any:
    """Trailing-ones count t(m) = v2(m+1) of an odd m != -1."""
    return v2(m + 1)


def syr(n: Any, ab: Any = COLLATZ) -> Any:
    """One Syracuse block: (odd image, valuation of the block)."""
    a, b = ab
    m = a * n + b
    v = v2(m)
    return m >> v, v


def class_t(r: Any, d: Any) -> Any:
    """Trailing-ones of every n = r (mod 2^d), or None if undetermined (the all-ones residue leaves t unread at depth d)."""
    t = 0
    while t < d and (r >> t) & 1:
        t += 1
    return t if t < d else None


def affine_data(vs: Any, ab: Any = COLLATZ) -> Any:
    """Exact affine form of an L-block window with valuations vs: Syr^L(n) = (a^L * n + rho) / 2^s.

    Returns (a^L, s, rho).
    """
    a, b = ab
    aL, rho, s = 1, 0, 0
    for v in vs:
        rho = a * rho + b * 2**s
        aL *= a
        s += v
    return aL, s, rho


def stop_after(L: Any) -> Any:
    """Stopping rule: fixed window length L (the bounded special case's rule shape)."""
    return lambda ts, vs: len(vs) >= L


def ceil_div(p: Any, q: Any) -> Any:
    """Ceiling of the rational p/q for integers p, q > 0."""
    return -(-p // q)


def check_partition(classes: Any) -> Any:
    """Classes are disjoint and cover all odd residues."""
    max_d = max(c['d'] for c in classes)
    covered = set()
    for c in classes:
        r, d = c['r'], c['d']
        if r % 2 == 0 or not 0 <= r < 2**d:
            return False, f'bad residue ({r}, {d})'
        for lift in range(r, 2**max_d, 2**d):
            if lift in covered:
                return False, f'overlap at {lift} mod 2^{max_d}'
            covered.add(lift)
    if len(covered) != 2 ** (max_d - 1):
        return False, 'incomplete cover of odd residues'
    return True, 'ok'


def check_v2_class(
    cls: Any, g: Any, q: Any, stop: Any, B: Any, ab: Any = COLLATZ
) -> Any:
    """Walk one class's determined symbol path until the rule fires; check legibility, firing, and the fired window's obligation.

    Returns (ok, why, threshold, path) with path = (ts, vs) walked.
    """
    a, b = ab
    r, d = cls['r'], cls['d']
    gauge = (lambda t: g[t]) if g is not None else (lambda t: Fraction(1))
    t0 = class_t(r, d)
    if t0 is None:
        return False, 'start t undetermined at class depth', None, ([], [])
    ts, vs = [t0], []
    r_i, d_i = r, d
    for _ in range(B):
        m = a * r_i + b
        v = v2(m)
        if v >= d_i:
            return False, 'valuation undetermined (depth exhausted)', None, (ts, vs)
        r_i = (m >> v) % 2 ** (d_i - v)
        d_i -= v
        t_i = class_t(r_i, d_i)
        if t_i is None:
            return False, 't undetermined (depth exhausted)', None, (ts, vs)
        vs.append(v)
        ts.append(t_i)
        if stop(ts, vs):
            aL, s, rho = affine_data(vs, ab)
            if g is not None and (ts[0] not in g or ts[-1] not in g):
                return False, 'gauge table missing a read t-value', None, (ts, vs)
            g_start, g_end = gauge(ts[0]), gauge(ts[-1])
            # (a^L*n + rho)/2^s * g_end <= q * n * g_start, i.e.
            #   n * (q * g_start * 2^s - a^L * g_end) >= rho * g_end.
            coeff = q * g_start * 2**s - aL * g_end
            if coeff <= 0:
                return False, 'leading coefficient non-positive', None, (ts, vs)
            bound = Fraction(rho) * g_end / coeff
            threshold = max(1, ceil_div(bound.numerator, bound.denominator))
            return True, 'ok', threshold, (ts, vs)
    return False, f'stopping rule did not fire within B={B} blocks', None, (ts, vs)


def check_v2_certificate(cert: Any, ab: Any = COLLATZ) -> Any:
    """Full check of a finite schema-v2 instantiation.

    Returns (valid, report dict); report carries the base-case bound
    (max class threshold), paper-side assumptions, and on rejection
    the witness class + symbol path.
    """
    g, q, stop, B = cert.get('g'), cert['q'], cert['stop'], cert['B']
    if not 0 < q < 1:
        return False, {'error': 'q must lie in (0,1)'}
    if g is not None and any(x <= 0 for x in g.values()):
        return False, {'error': 'gauge values must be positive'}
    assumptions = []
    if cert.get('partial'):
        assumptions.append('partition completed by paper-side families')
    else:
        ok, why = check_partition(cert['classes'])
        if not ok:
            return False, {'error': f'partition: {why}'}
    if g is not None:
        assumptions.append('gauge beyond table and alpha != 1 are paper-side')
    thresholds = []
    for cls in cert['classes']:
        ok, why, threshold, path = check_v2_class(cls, g, q, stop, B, ab)
        if not ok:
            return False, {'error': why, 'class': cls, 'path': path}
        thresholds.append(threshold)
    return True, {'base_case_bound': max(thresholds), 'assumptions': assumptions}


# The two accepted certificates the legs use.

TOY_MAP = (1, 1)
TOY_CERT = {
    'g': None,
    'q': Fraction(3, 4),
    'classes': [
        {'r': 1, 'd': 4},
        {'r': 3, 'd': 4},
        {'r': 5, 'd': 4},
        {'r': 7, 'd': 5},
        {'r': 15, 'd': 6},
    ],
    'stop': stop_after(1),
    'B': 1,
    'partial': True,
}

SPINE_CERT = {
    'g': {1: Fraction(1), 2: Fraction(2)},
    'q': Fraction(9, 10),
    'classes': [{'r': 3, 'd': 3}],
    'stop': stop_after(1),
    'B': 1,
    'partial': True,
}


def check_acceptance() -> None:
    """Legs 1+2: both witness certificates are accepted with the exact expected base-case bound."""
    valid, report = check_v2_certificate(TOY_CERT, TOY_MAP)
    if not (valid):
        raise AssertionError(report)
    if not (report['base_case_bound'] == 2):
        raise AssertionError(report)
    valid, report = check_v2_certificate(SPINE_CERT)
    if not (valid):
        raise AssertionError(report)
    if not (report['base_case_bound'] == 2):
        raise AssertionError(report)


def check_rejections() -> None:
    """Legs 3+4: partition enforcement and gauge legibility."""
    cert = dict(SPINE_CERT)
    cert.pop('partial')
    cert = {**cert, 'g': None}
    valid, report = check_v2_certificate(cert)
    if not (not valid and 'partition' in report['error']):
        raise AssertionError(report)
    cert = {
        'g': {1: Fraction(1)},
        'q': Fraction(1, 2),
        'classes': [{'r': 7, 'd': 3}],
        'stop': stop_after(1),
        'B': 1,
        'partial': True,
    }
    valid, report = check_v2_certificate(cert)
    if not (not valid and 'start t undetermined' in report['error']):
        raise AssertionError(report)


def scan_members(
    cert: Any, ab: Any, lifts: Any, rho_shift: Any = 0, q_override: Any = None
) -> Any:
    """Leg 5 core: validate each accepted class against real orbits.

    For every member n = r + 2^d * s (s < lifts) of every class:
    the real orbit's first-window symbols equal the class-determined
    path, and the exact obligation holds at the reported (inclusive)
    threshold. Returns the number of violations found (0 = green).
    rho_shift/q_override corrupt the prediction/margin for the
    mutation legs.
    """
    g, q, stop, B = cert.get('g'), cert['q'], cert['stop'], cert['B']
    q = q_override if q_override is not None else q
    gauge = (lambda t: g[t]) if g is not None else (lambda t: Fraction(1))
    bad = 0
    for cls in cert['classes']:
        ok, why, threshold, (ts, vs) = check_v2_class(cls, g, cert['q'], stop, B, ab)
        if not (ok):
            raise AssertionError(why)
        aL, s, rho = affine_data(vs, ab)
        rho += rho_shift
        r, d = cls['r'], cls['d']
        for k in range(lifts):
            n = r + 2**d * k
            # real orbit: walk the window, collect symbols
            m, real_vs, real_ts = n, [], [t_of(n)]
            for _v in vs:
                m, rv = syr(m, ab)
                real_vs.append(rv)
                real_ts.append(t_of(m))
            predicted = (aL * n + rho) >> s
            if real_vs != vs or real_ts != ts or predicted != m:
                bad += 1
                continue
            if n >= threshold:
                if Fraction(m) * gauge(ts[-1]) > q * Fraction(n) * gauge(ts[0]):
                    bad += 1
    return bad


def check_cross_validation(lifts: Any) -> None:
    """Leg 5: zero violations on both certificates, real orbits."""
    if not (scan_members(TOY_CERT, TOY_MAP, lifts) == 0):
        raise AssertionError(
            'check failed: scan_members(TOY_CERT, TOY_MAP, lifts) == 0'
        )
    if not (scan_members(SPINE_CERT, COLLATZ, lifts) == 0):
        raise AssertionError(
            'check failed: scan_members(SPINE_CERT, COLLATZ, lifts) == 0'
        )


def check_mutations(lifts: Any) -> None:
    """Leg 6: the harness detects corrupted windows and margins."""
    # (A) corrupted affine composition: predicted endpoint off by one.
    if not (scan_members(SPINE_CERT, COLLATZ, lifts, rho_shift=2**1) > 0):
        raise AssertionError(
            'check failed: scan_members(SPINE_CERT, COLLATZ, lifts, rho_shift=2 ** 1) > 0'
        )
    # (B) margin below the exact bound: (3n+1)/2 <= (1/2)*2n fails
    # for every member of 3 mod 8.
    if not (scan_members(SPINE_CERT, COLLATZ, lifts, q_override=Fraction(1, 2)) > 0):
        raise AssertionError(
            'check failed: scan_members(SPINE_CERT, COLLATZ, lifts, q_override=Fraction(1, 2)) > 0'
        )
    # (C) gauge table missing a read t-value (the window lands t = 1).
    cert = {**SPINE_CERT, 'g': {2: Fraction(2)}}
    valid, report = check_v2_certificate(cert)
    if not (not valid and 'missing a read t-value' in report['error']):
        raise AssertionError(report)
    # (D) overlapping classes rejected (3 mod 8 lifts into 3 mod 4).
    cert = {
        'g': None,
        'q': Fraction(3, 4),
        'classes': [{'r': 1, 'd': 2}, {'r': 3, 'd': 2}, {'r': 3, 'd': 3}],
        'stop': stop_after(1),
        'B': 1,
    }
    valid, report = check_v2_certificate(cert, TOY_MAP)
    if not (not valid and 'overlap' in report['error']):
        raise AssertionError(report)
    # (E) q >= 1 rejected outright.
    cert = {**SPINE_CERT, 'q': Fraction(1)}
    valid, report = check_v2_certificate(cert)
    if not (not valid and 'q must lie in (0,1)' in report['error']):
        raise AssertionError(report)


def main() -> Any:
    """Run the evidence verification suite."""
    quick = '--quick' in sys.argv[1:]
    lifts = 2**8 if quick else 2**14
    print(
        'L38 evidence: schema-v2 certificate checker '
        f'({"quick" if quick else "full"} mode, {lifts} lifts/class)'
    )
    check_acceptance()
    print(
        '1+2. acceptance: toy (1,1) and spine-class (3,1) '
        'certificates accepted, base-case bound 2 each: OK'
    )
    check_rejections()
    print('3+4. rejections: partition enforcement and all-ones legibility: OK')
    check_cross_validation(lifts)
    print(
        f'5. cross-validation vs real orbits ({lifts} lifts/class, '
        'symbols + inclusive-threshold obligation, exact): OK'
    )
    check_mutations(lifts)
    print(
        '6. mutation falsifiability (corrupt window, low margin, '
        'gauge gap, overlap, q >= 1): OK'
    )
    print('ALL CHECKS PASSED')
    return 0


if __name__ == '__main__':
    sys.exit(main())
