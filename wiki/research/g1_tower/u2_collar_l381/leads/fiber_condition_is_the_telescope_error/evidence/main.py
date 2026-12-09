#!/usr/bin/env python3
"""The exceptional-fiber identity, checked exactly, with the escape audit.

THE IDENTITY (the lead's content). For every anchor pair A -> B of a
positive shortcut-T orbit (N steps, O odd, E = N - O even, E >= 1, H
consecutive-anchor hops, nu = N + d_B - d_A, mantissa ratio u = m_B/m_A,
beta_u = log2 u), L381's pair ledger 2^nu m_B = 3^O m_A + c' (c' odd > 0)
gives the EXACT identity

    beta_u - O*L3 = eps - nu,     eps := log2( 2^nu m_B / (3^O m_A) ),

so, nu being an integer,

    || O*L3 - beta_u ||  =  || eps ||  <=  eps
                         =  log2(1 + c'/(3^O m_A))
                         <=  log2(e) * c'/(3^O m_A)
                         <   log2(e) * H / X,

X = min interior anchor value, the last step by L579(vi)/L379's f-bracket
(eps = sum_h log2 f_h, 0 < log2 f_h < log2(1 + 1/x_{r_{h+1}})).

Consequence: whenever 171*O*c' < 3^O m_A (an exact integer test, using
log2(e) < 3/2), the pair satisfies O*||O L3 - beta_u|| < 1/114 and is ON
its ratio's exceptional fiber -- so K5's off-fiber hypothesis FAILS on it
and K5 cannot kill it.

Phase 1 checks, in exact integer arithmetic, no floats in any verdict:
  ledger      2^nu m_B = 3^O m_A + c' with c' odd, and c' equals the
              explicit hop sum of L580's bridge identity
  onfiber     the certified on-fiber test 171*O*c' < 3^O m_A
  escape      the pairs that FAIL the on-fiber certificate
  k5value     whether the pair also meets K5's value hypothesis
              (every even-step value >= 114*O*E/ln2; tested exactly as
              165*O*E <= Y since 114/ln2 < 165)
Mutation controls: a reversed carry and a dropped +1 must break the
ledger; an inflated on-fiber constant must change the escape count.

Phase 2 (the escape audit): every pair that fails the certificate AND
meets K5's value hypothesis is decided ON/OFF fiber EXACTLY:

  ||eps|| < 1/(114 O)  <=>  1/2 < (Phi/2^k)^(114 O) < 2,
  k = the nearest-power-of-2 exponent of Phi,

in exact Fraction arithmetic. If any such pair were OFF fiber, L381
COROLLARY K5 would declare an existing pair impossible -- so phase 2 is
also an adversarial consistency test of the tier-0 row L381.

Exit 0 iff phase-1 failures are all zero AND phase 2 finds no OFF-fiber
pair. A positional output path is accepted and defaults to
``output/results.json`` beside this script.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

STEP_CAP = 400_000
MAX_PAIR_HOPS = 12
DECISION_BIT_CAP = 4_000_000


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer n."""
    if n <= 0:
        raise ValueError(f'expected positive integer, got {n}')
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    """Return one shortcut Collatz step T(x)."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(seed: int) -> list[int]:
    """Return the shortcut Collatz orbit from seed to 1."""
    xs = [seed]
    while xs[-1] != 1:
        if len(xs) > STEP_CAP:
            raise RuntimeError('step cap')
        xs.append(T(xs[-1]))
    return xs


def domain() -> list[tuple[str, int]]:
    """Return the test seed domain."""
    out = [(f'ord:{n}', n) for n in range(1, 2000)]
    for bits in range(3, 121):
        out.append((f'top1:{bits}', 2**bits - 1))
        out.append((f'top3:{bits}', 2**bits - 3))
        out.append((f'top5:{bits}', 2**bits - 5))
    out.append(('long:2^61-1', 2**61 - 1))
    out.append(('big', 12345678901234567))
    return out


def floor_log2(fr: Fraction) -> int:
    """Return exact floor(log2(fr)) for fr > 0, by integer bit lengths."""
    k = fr.numerator.bit_length() - fr.denominator.bit_length()
    while Fraction(2) ** (k + 1) <= fr:
        k += 1
    while fr < Fraction(2) ** k:
        k -= 1
    return k


def nearest_pow2_exponent(fr: Fraction) -> int:
    """Return the integer k minimizing |log2(fr) - k|."""
    k = floor_log2(fr)
    # fr/2^k <= 2^(k+1)/fr  <=>  fr^2 <= 2^(2k+1)
    return k if fr * fr <= Fraction(2) ** (2 * k + 1) else k + 1


def main() -> int:
    """Run phase-1 exact ledger checks and phase-2 escape audit."""
    fail = {
        'ledger': 0,
        'ledger_hopsum': 0,
        'cprime_odd': 0,
        'mut_carry': 0,
        'mut_plusone': 0,
    }
    work = {
        'pairs': 0,
        'onfiber_certified': 0,
        'escape': 0,
        'escape_and_k5value': 0,
        'cases': 0,
    }
    audit = {
        'cert_fail_and_k5value': 0,
        'exact_on_fiber': 0,
        'exact_off_fiber': 0,
        'exponent_too_large_to_decide': 0,
    }
    audit_rows: list[dict] = []
    mut_inflated_escape = 0

    for label, seed in domain():
        xs = orbit(seed)
        n = len(xs)
        dep = [v2(x + 1) for x in xs]
        anch = [k for k in range(n) if dep[k] >= 1 and (k == 0 or dep[k - 1] == 0)]
        work['cases'] += 1

        for i in range(len(anch) - 1):
            for H in range(1, min(MAX_PAIR_HOPS, len(anch) - 1 - i) + 1):
                a, b = anch[i], anch[i + H]
                dA, dB = dep[a], dep[b]
                mA = (xs[a] + 1) >> dA
                mB = (xs[b] + 1) >> dB
                N = b - a
                odd_steps = sum(1 for k in range(a, b) if xs[k] & 1)
                E = N - odd_steps
                nu = N + dB - dA
                work['pairs'] += 1

                # L381's pair ledger, exactly
                cp = mB * 2**nu - mA * 3**odd_steps
                if cp <= 0:
                    fail['ledger'] += 1
                    continue
                if cp % 2 == 0:
                    fail['cprime_odd'] += 1
                # c' equals the explicit bridge hop sum (L580's (11))
                ch = anch[i : i + H + 1]
                ds = [dep[r] for r in ch]
                gs = [ch[j + 1] - (ch[j] + ds[j]) for j in range(H)]
                Ap = [0]
                for j in range(H):
                    Ap.append(Ap[-1] + ds[j + 1] + gs[j])
                Dt = [0] * (H + 1)
                for j in range(H - 1, -1, -1):
                    Dt[j] = Dt[j + 1] + ds[j]
                hopsum = sum(
                    (2 ** gs[j] - 1) * 2 ** Ap[j] * 3 ** Dt[j + 1] for j in range(H)
                )
                if hopsum != cp or Ap[-1] != nu or Dt[0] != odd_steps:
                    fail['ledger_hopsum'] += 1
                # mutation controls on the ledger
                if mB * 2**nu == mA * 3**odd_steps - hopsum:
                    fail['mut_carry'] += 1
                if mB * 2**nu == mA * 3**odd_steps + hopsum - 1:
                    fail['mut_plusone'] += 1

                # certified on-fiber test:  171 * O * c' < 3^O m_A
                onfiber = 171 * odd_steps * cp < mA * 3**odd_steps
                if onfiber:
                    work['onfiber_certified'] += 1
                else:
                    work['escape'] += 1
                    # K5's value hypothesis, exact
                    evens = [xs[k] for k in range(a, b) if not xs[k] & 1]
                    Y = min(evens) if evens else 0
                    k5v = bool(evens) and 165 * odd_steps * E <= Y
                    if k5v:
                        work['escape_and_k5value'] += 1
                        audit['cert_fail_and_k5value'] += 1
                        # phase 2: decide exactly
                        R = Fraction(mB * 2**nu, mA * 3**odd_steps)
                        k = nearest_pow2_exponent(R)
                        S = R / Fraction(2) ** k
                        q = 114 * odd_steps
                        if (
                            q
                            * max(
                                S.numerator.bit_length(),
                                S.denominator.bit_length(),
                            )
                            > DECISION_BIT_CAP
                        ):
                            audit['exponent_too_large_to_decide'] += 1
                            verdict = 'undecided(exponent too large)'
                        else:
                            Sq = S**q
                            on = Fraction(1, 2) < Sq < 2
                            verdict = 'ON fiber' if on else 'OFF fiber'
                            audit['exact_on_fiber' if on else 'exact_off_fiber'] += 1
                        if len(audit_rows) < 12:
                            audit_rows.append(
                                {
                                    'label': label,
                                    'O': odd_steps,
                                    'E': E,
                                    'H': H,
                                    'mA': mA,
                                    'mB': mB,
                                    'xA': xs[a],
                                    'xB': xs[b],
                                    'min_even': Y,
                                    'verdict': verdict,
                                }
                            )
                # sensitivity control: 171 -> 171*2^40 must move the count
                if not (171 * 2**40 * odd_steps * cp < mA * 3**odd_steps):
                    mut_inflated_escape += 1

    controls_ok = mut_inflated_escape > work['escape']
    ok = (
        all(v == 0 for v in fail.values())
        and audit['exact_off_fiber'] == 0
        and audit['exponent_too_large_to_decide'] == 0
        and controls_ok
    )
    out = {
        'ok': ok,
        'failures': fail,
        'work': work,
        'audit': audit,
        'audit_rows': audit_rows,
        'mutation_inflated_constant_escape_count': mut_inflated_escape,
    }
    for k, v in sorted(fail.items()):
        print(f'{"PASS" if v == 0 else "FAIL"}  {k}  failures={v}')
    print('work: ' + ' '.join(f'{k}={v}' for k, v in sorted(work.items())))
    print('audit: ' + json.dumps(audit, sort_keys=True))
    print(
        f'mutation(inflated constant) escapes={mut_inflated_escape} '
        f'vs real escapes={work["escape"]} -> meaningful={controls_ok}'
    )
    dest = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).parent / 'output' / 'results.json'
    )
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, indent=1, sort_keys=True) + '\n')
    print(f'wrote {dest}')
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
