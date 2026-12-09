#!/usr/bin/env python3
"""Evidence for the mahler_genre_no_escape_strip lead (THEOREM NT, candidate).

Checks, all exact (integers and Fractions; no floating point in any verdict):

 1. certificates: 3^306 < 2^485 (so log2 3 < 485/306) and 2^10 > 3^5 (so
    2 > log2 3); the two family certificates 3^11 < 2^18 and 3^12 > 2^19.
 2. closing-L grid: for s in {2,3,4}, p in {2,3,4,6}, the GUARANTEED vanishing
    order omega >= 2L+1+floor(p/s) satisfies omega*s > (Ls+p)*log2 3 for some
    L <= 2, via the exact bracketing (never a float): omega*s*306 > (Ls+p)*485.
 3. the engine end-to-end on four concrete grammars H = P + c H(x^s), including
    s = 3 and s = 4 and negative c: the Pade pair (deg B <= L, deg A <= M =
    L + floor(p/s)) is CONSTRUCTED by exact linear algebra over Q; checks:
    ord(BH - A) >= L+M+1 for L = 0..3; the n = 3 iteration identity
    H(x) = sum_{j<3} c^j P(x^{s^j}) + c^3 H(x^{s^3}) coefficientwise; cleared
    integrality of 3^{D E_n} B(q_n) and 3^{D E_n}(B(q_n)U_n + c^n A(q_n)) at
    E_n = s^{n-1}(Ls+p) for n = 1..3; and the exact valuation
    v_2(R(q_n)) = v_2(r_omega) + omega * D * s^n at one n with D s^n > v_2(r_omega)
    (tail certified strictly larger).
 4. non-rationality evidence for the family's H_g (finite scope, stated): the
    coefficient support's zero-runs grow without bound to the horizon while
    nonzero coefficients persist.
 5. mutation control (rebuilt, names its failing predicate): P = x - c x^s
    telescopes to H = x, a RATIONAL solution — the theorem's non-rationality
    hypothesis fails and the conclusion is false there (H(q) = q in Q), so the
    hypothesis is load-bearing, not decorative.

Scope: finite computational evidence only; the quantified theorem rests on the
derivation on the lead page, not on this sampling.

Usage: main.py [report.json]    (default: output/report.json beside this
driver; exit 0 iff every check passes)
"""

from __future__ import annotations

import itertools
import json
import os
import sys
from fractions import Fraction
from math import gcd, lcm
from typing import Any

CHECKS = []


def check(name: Any, ok: Any, details: Any) -> None:
    """Compute check."""
    CHECKS.append({'name': name, 'pass': bool(ok), 'details': details})
    print(('[PASS] ' if ok else '[FAIL] ') + name + ': ' + str(details)[:600])


def v2_int(x: Any) -> Any:
    """Compute v2 int."""
    if not (x != 0):
        raise AssertionError('check failed: x != 0')
    return (x & -x).bit_length() - 1


def v2_frac(fr: Any) -> Any:
    """Compute v2 frac."""
    if fr.numerator == 0:
        return None
    return v2_int(fr.numerator) - v2_int(fr.denominator)


def h_coeffs(s: Any, c: Any, pcoeffs: Any, jmax: Any) -> Any:
    """H = sum_m c^m P(x^{s^m}) via h_j = p_j + c h_{j/s} (s | j), h_0 = 0."""
    h = [0] * (jmax + 1)
    for j in range(1, jmax + 1):
        val = pcoeffs[j] if j < len(pcoeffs) else 0
        if j % s == 0:
            val += c * h[j // s]
        h[j] = val
    return h


def remainder(bpoly: Any, apoly: Any, h: Any, jmax: Any) -> Any:
    """Compute remainder."""
    r = [0] * (jmax + 1)
    for i, bi in enumerate(bpoly):
        if bi:
            for j in range(jmax + 1 - i):
                if h[j]:
                    r[i + j] += bi * h[j]
    for j, aj in enumerate(apoly):
        r[j] -= aj
    return r


def solve_pade(h: Any, ldeg: Any, mdeg: Any) -> Any:
    """Nonzero integer (B, A) with deg B <= ldeg, deg A <= mdeg and BH - A vanishing in degrees 0..ldeg+mdeg, by Gaussian elimination over Q."""
    nb, na = ldeg + 1, mdeg + 1
    nun, neq = nb + na, ldeg + mdeg + 1
    rows = []
    for k in range(neq):
        row = [Fraction(0)] * nun
        for i in range(nb):
            if 0 <= k - i < len(h):
                row[i] = Fraction(h[k - i])
        if k < na:
            row[nb + k] = Fraction(-1)
        rows.append(row)
    pivots = []
    r = 0
    for col in range(nun):
        piv = next((rr for rr in range(r, len(rows)) if rows[rr][col] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][col]
        rows[r] = [x / pv for x in rows[r]]
        for rr in range(len(rows)):
            if rr != r and rows[rr][col] != 0:
                f = rows[rr][col]
                rows[rr] = [x - f * y for x, y in zip(rows[rr], rows[r])]
        pivots.append(col)
        r += 1
        if r == len(rows):
            break
    free = [c0 for c0 in range(nun) if c0 not in pivots]
    if not (free):
        raise AssertionError('no free unknown: the counting argument failed')
    sol = [Fraction(0)] * nun
    sol[free[0]] = Fraction(1)
    for rr in range(len(pivots) - 1, -1, -1):
        col = pivots[rr]
        sol[col] = -sum(rows[rr][c2] * sol[c2] for c2 in range(col + 1, nun))
    den = 1
    for x in sol:
        den = lcm(den, x.denominator)
    soli = [int(x * den) for x in sol]
    g = 0
    for x in soli:
        g = gcd(g, abs(x))
    soli = [x // g for x in soli]
    return soli[:nb], soli[nb:]


def main() -> None:
    """Run the evidence verification suite."""
    default_report = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 'output', 'report.json'
    )
    report_path = sys.argv[1] if len(sys.argv) > 1 else default_report

    # 1 --- certificates
    certs = {
        '3^306 < 2^485': pow(3, 306) < pow(2, 485),
        '2^10 > 3^5': pow(2, 10) > pow(3, 5),
        '3^11 < 2^18': pow(3, 11) < pow(2, 18),
        '3^12 > 2^19': pow(3, 12) > pow(2, 19),
    }
    check('integer_certificates', all(certs.values()), certs)

    # 2 --- closing-L grid on the guaranteed order, exact bracketing
    grid = []
    okall = True
    for s in (2, 3, 4):
        for p in (2, 3, 4, 6):
            lmin = None
            for ldeg in range(0, 3):
                omega = 2 * ldeg + 1 + p // s
                if omega * s * 306 > (ldeg * s + p) * 485:
                    lmin = ldeg
                    break
            okall &= lmin is not None
            grid.append({'s': s, 'p': p, 'closing_L': lmin})
    check('closing_L_le_2_for_every_cell_exact_bracketing', okall, grid)

    # 3 --- the engine on concrete grammars
    rows = []
    okall = True
    for s, c, pc, label in (
        (2, 4, [0, 0, 1, 2], 'family g=1'),
        (3, 5, [0, 1, 1], 's=3'),
        (2, -3, [0, 0, 0, 1], 'negative c'),
        (4, 9, [0, 0, 1, 0, 0, 0, 0, 1], 's=4'),
    ):
        jmax = 700
        p = max(j for j in range(len(pc)) if pc[j])
        h = h_coeffs(s, c, pc, jmax)
        # iteration identity, n = 3, coefficientwise
        lhs = list(h)
        for j in range(3):
            cj = c**j
            for e in range(len(pc)):
                if pc[e] and e * (s**j) <= jmax:
                    lhs[e * (s**j)] -= cj * pc[e]
        it_ok = all(
            lhs[j] == ((c**3) * h[j // (s**3)] if j % (s**3) == 0 else 0)
            for j in range(jmax + 1)
        )
        # Pade pairs, L = 0..3
        pade_ok = True
        chosen = None
        prows = []
        for ldeg in range(0, 4):
            mdeg = ldeg + p // s
            b, a = solve_pade(h, ldeg, mdeg)
            rc = remainder(b, a, h, jmax)
            omega = next((j for j in range(jmax + 1) if rc[j]), None)
            bound_ok = omega is not None and omega >= ldeg + mdeg + 1
            closes = (
                omega is not None and (ldeg + mdeg + 1) * s * 306 > (ldeg * s + p) * 485
            )
            pade_ok &= bound_ok
            prows.append({'L': ldeg, 'M': mdeg, 'omega': omega, 'closes': closes})
            if closes and chosen is None:
                chosen = (ldeg, mdeg, b, a, rc, omega)
        # cleared integrality + exact valuation on the chosen pair, D = 1
        dd = 1
        cl_ok = val_ok = False
        val_cell = None
        if chosen:
            ldeg, mdeg, b, a, rc, omega = chosen
            if not (omega is not None):  # chosen only from closing rows
                raise AssertionError('check failed: omega is not None')
            q = Fraction(2, 3)
            cl_ok = True
            for n in (1, 2, 3):
                en = (s ** (n - 1)) * (ldeg * s + p)
                qn = q ** (s**n)
                bq = sum(bi * qn**i for i, bi in enumerate(b))
                aq = sum(ai * qn**i for i, ai in enumerate(a))
                un = sum(
                    (c**j)
                    * sum(pc[e] * q ** (e * (s**j)) for e in range(len(pc)) if pc[e])
                    for j in range(n)
                )
                t1 = pow(3, dd * en) * bq
                t2 = pow(3, dd * en) * (bq * un + (c**n) * aq)
                cl_ok &= t1.denominator == 1 and t2.denominator == 1
            vr = v2_int(rc[omega])
            n = 1
            while dd * (s**n) <= vr + 1:
                n += 1
            n = min(n + 1, 7)
            t = dd * (s**n)
            jcap = max(4 * omega, 60)
            qn = Fraction(pow(2, t), pow(3, t))
            acc = Fraction(0)
            qp = Fraction(1)
            for j in range(jcap + 1):
                if rc[j]:
                    acc += rc[j] * qp
                qp *= qn
            v = v2_frac(acc)
            tail_ok = v is not None and (jcap + 1) * t > v
            val_ok = tail_ok and v == vr + omega * t
            val_cell = {'n': n, 't': t, 'v': v, 'predicted': vr + omega * t}
        ok = it_ok and pade_ok and cl_ok and val_ok
        okall &= ok
        rows.append(
            {
                'grammar': label,
                's': s,
                'c': c,
                'p': p,
                'ok': ok,
                'iteration_id': it_ok,
                'pade': prows,
                'cleared_integral': cl_ok,
                'valuation': val_cell,
            }
        )
    check('engine_on_general_grammars', okall, rows)

    # 4 --- H_g non-rationality evidence (finite scope)
    rows = []
    okall = True
    for g in (1, 2, 3):
        jmax = 3000
        h = h_coeffs(2, 1 << (2 * g), [0, 0, 1, 1 << g], jmax)
        nz = [j for j in range(jmax + 1) if h[j]]
        gaps = [b - a - 1 for a, b in itertools.pairwise(nz)]
        record = []
        best = -1
        for x in gaps:
            if x > best:
                best = x
                record.append(x)
        ok = best >= 500 and len(nz) >= 20
        okall &= ok
        rows.append(
            {
                'g': g,
                'record_zero_runs': record,
                'nonzero_count': len(nz),
                'scope': 'finite horizon j <= 3000; unboundedness rests on '
                'the support formula {2^{m+1}} u {3*2^m}',
            }
        )
    check('H_g_zero_runs_grow_nonzeros_persist_finite_scope', okall, rows)

    # 5 --- mutation control: rational solution when P = x - c x^s
    s, c = 2, 4
    pc = [0, 1, -c]  # P = x - 4 x^2, s = 2
    h = h_coeffs(s, c, pc, 400)
    telescoped_to_x = h[1] == 1 and all(h[j] == 0 for j in range(2, 401))
    nz = [j for j in range(401) if h[j]]
    check(
        'mutation_control_P_eq_x_minus_c_xs_rebuilds_rational_H',
        telescoped_to_x,
        {
            'rebuilt': 'H = P + cH(x^s) with P = x - c x^s telescopes to H = x',
            'support': nz,
            'failing_predicate': (
                "'H is not a rational function' — fails here "
                '(H = x, and H(q) = q is rational), so the '
                "theorem's hypothesis is load-bearing; no "
                'unbounded zero-run structure exists to feed '
                'the non-rationality argument'
            ),
        },
    )

    failures = [c0 for c0 in CHECKS if not c0['pass']]
    report = {
        'lead': 'mahler_genre_no_escape_strip',
        'claim_scope': 'finite computational evidence only; the quantified statement '
        "rests on the lead page's derivation",
        'checks': CHECKS,
        'n_checks': len(CHECKS),
        'n_failures': len(failures),
    }
    os.makedirs(os.path.dirname(os.path.abspath(report_path)), exist_ok=True)
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=1, default=str)
    print(f'wrote {report_path}: {len(CHECKS)} checks, {len(failures)} failures')
    sys.exit(0 if not failures else 1)


if __name__ == '__main__':
    main()
