"""Certify the affine loop that gives unbounded fixed-entry terminal guards.

The proof is an induction in the number of loop repetitions; tests below
also exercise the modular lift and both complete words at selected powers.
"""

from pathlib import Path
from fractions import Fraction as F
import json
from .fixed import require, scale, value
from .modular import ray_exponent

ROOT = Path(__file__).resolve().parents[1] / 'assets'
P = (1, 2, 1, 2, 2)
Q = (1, 2, 1, 2, 1, 2, 2)


def trace(start, word):
    cur = start
    prods = []
    for e in word:
        p = scale(cur, 3, 1)
        prods.append(p)
        cur = scale(p, F(1, 2**e))
    return cur, prods


def run():
    data = json.loads((ROOT / 'pump_witness.json').read_text())
    require(data['macros'] == [2, 1, 2, 1, 2], 'source loop ABABA')
    sw = tuple(a for m in data['macros'] for a in P * m + Q)
    tw = tuple(data['target'])
    require(
        len(sw) == len(tw) == 75 and sum(sw) == sum(tw) == 119, 'matched loop counts'
    )
    n = E = C = 0
    for m in data['macros']:
        nn, ee = 5 * m + 7, 8 * m + 11
        C = 3**nn * C + 2 ** (E + 8 * m)
        n += nn
        E += ee
    N = 3**75
    B = 2**119
    rho = F(N, B)
    delta = F(C, B)
    require(N < B and rho + delta < 1, 'positive contractions above one')
    source_end, sp = trace((F(93312, 13), F(319, 13)), sw)
    target_end, tp = trace((F(16), F(27)), tw)
    require(
        source_end == (F(93312, 13) * rho, F(93312, 13) * delta + F(319, 13)),
        'source original and normalized coordinates agree',
    )
    require(
        target_end == (16 * rho, 16 * delta + 27),
        'return to the exact same entry 16z+27',
    )
    # Use one actual source production as payer for every target production.
    floor = 1000
    payers = [
        (i, p)
        for i, p in enumerate(sp, 1)
        if all(
            p[0] >= q[0] and value((p[0] - q[0], p[1] - q[1]), floor) > 0 for q in tp
        )
    ]
    require(bool(payers), 'uniform full-height payer')
    payer_i, payer = payers[0]
    require(
        (N * 10 + C - B * 10) % 13 == 0, 'loop preserves the actual normalized residue'
    )
    base = json.loads((ROOT / 'fixed_entry_terminal_witness.json').read_text())
    Ck = base['C']
    t = 96
    tests = []
    for k in range(26):
        if k in (0, 1, 2, 3, 7, 13, 25):
            logs = ray_exponent(Ck, t, 1)
            require(logs is not None, 'exponent lift for every tested repetition')
            J, L = logs
            threshold = 119 * k + 10000
            if J < threshold:
                J += ((threshold - J + L - 1) // L) * L
            # The endpoint exponent belongs to the original terminal progression.
            require(
                (J - 119 * k - base['J0']) % base['period'] == 0,
                'same certified terminal endpoint family',
            )
            # Each root in the pulled-back source has the native pump prefix:
            # check it directly in the 2-adics at finite precision.
            target_word = tw * k + tuple(base['target_prefix'])
            source_word = sw * k + tuple(base['source_prefix'])
            K = sum(source_word) + sum(target_word) + 100
            zmod = (-Ck * pow(3**t, -1, 2**K)) % 2**K
            xmod = (93312 * zmod + 319) * pow(13, -1, 2**K) % 2**K
            ymod = (16 * zmod + 27) % 2**K

            def native_prefix(y, word):
                cur = y
                bits = K
                for e in word:
                    prod = (3 * cur + 1) % 2**bits
                    require(
                        prod != 0 and (prod & -prod).bit_length() - 1 == e,
                        'literal native prefix of pumped family',
                    )
                    cur = prod // 2**e
                    bits -= e

            native_prefix(xmod, source_word)
            native_prefix(ymod, target_word)
            tests.append(
                dict(
                    k=k,
                    t=t,
                    J0=J,
                    period=L,
                    source_escape=75 * k + 134,
                    target_terminal=75 * k + 96,
                )
            )
        Ck = B * Ck + 3**t * C
        t += 75
    out = dict(
        source_word=sw,
        target_word=tw,
        source_loop_C=C,
        source_loop_N=N,
        source_loop_B=B,
        source_payer_step=payer_i,
        source_payer=[str(v) for v in payer],
        loops='k>=0; source and target both gain (75k,119k)',
        target_terminal='75k+96',
        source_escape='75k+134',
        target_even='J+4',
        source_even_at_target_terminal='119k+152',
        tested_powers=tests,
        standing='symbolic one-loop identities plus modular-lift induction; no ordinary source cycle',
    )
    print(
        {
            key: out[key]
            for key in (
                'source_loop_C',
                'source_payer_step',
                'source_payer',
                'target_terminal',
                'source_escape',
            )
        },
        flush=True,
    )
    print('tested powers', [t['k'] for t in tests], flush=True)

    require(
        payer_i == 1 and C == 1566473289457100471068354429911040,
        'literal loop constant and first-production payer',
    )
    return out
