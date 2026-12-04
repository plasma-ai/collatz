"""Rebuild current/depth weights in the literal transported tail interval.

Independent arbitrary-precision CRT generation; no imported full past set,
no interval reset and no residue-independence assumption.
"""

from collections import Counter
import json

from locations import OUTPUT as HERE


def need(p, message):
    if not p:
        raise RuntimeError(message)


def ceildiv(n, d):
    return -(-n // d)


def target(b):
    k = 0
    while 3**k <= 2 ** (b + 1):
        k += 1
    return k


def replay(p, ktarget):
    z = p
    out = []
    k = 0
    while k < ktarget:
        d = 3 if (2 * z - 1) % 27 == 0 else 2
        need((2 * z - 1) % 3**d == 0, 'literal canonical inverse')
        z = 2**d * ((2 * z - 1) // 3**d)
        need(z >= 4 and (z & -z) == 2**d, 'positive exact inverse depth')
        out.append(d)
        k += d
    return out, z, k


def check(b, ell, word):
    j = k = c = 0
    code = 1
    for d in word:
        c = 2 ** (d + 1) * c + 2**d * 3**k
        j += d + 1
        k += d
        code = 2 * code + d - 2
    need(k >= ell and k - word[-1] < ell, 'canonical first-crossing prefix')
    kb = target(b)
    rem = kb - k
    dyadic = 2 ** (j + 4)
    lo = ceildiv(2**j * 2**b - c, 3**k)
    hi = ceildiv(2**j * 2 ** (b + 1) - c, 3**k) - 1
    phases = {r: ((2**j * r - c) * pow(3**k, -1, dyadic)) % dyadic for r in (4, 8, 12)}
    weights = Counter()
    values = set()
    witness = {}
    nodes = 0
    twins = 0
    powers = [3**n for n in range(rem + 4)]

    def walk(jt, kt, res, old, first, last):
        nonlocal nodes, twins
        nodes += 1
        if kt >= rem:
            ternary = powers[kt]
            period = ternary * dyadic
            need(
                period > hi - lo,
                'at most one literal lift per guarded row and tail word',
            )
            inv = pow(ternary, -1, dyadic)
            for r, vphase in phases.items():
                base = res + ternary * (((vphase - res) * inv) % dyadic)
                v = base + period * ceildiv(lo - base, period)
                if v > hi:
                    continue
                oldend = old + 2**jt * ((v - res) // ternary)
                if oldend < 4:
                    continue
                if last == 2 and oldend % 3 == 0:
                    twins += 1
                    continue
                numer = 3**k * v + c
                need(numer % 2**j == 0, 'integer transport')
                p = numer // 2**j
                need(
                    2**b <= p < 2 ** (b + 1) and p % 16 == r,
                    'original interval and current residue',
                )
                actual, oldactual, ka = replay(p, kb)
                need(
                    actual[: len(word)] == word and actual[len(word)] == first,
                    'prefix and next depth retained',
                )
                need(
                    ka == k + kt and oldactual == oldend,
                    'complete tail budget and endpoint',
                )
                need(p not in values, 'canonical integer ownership')
                values.add(p)
                weights[r, first] += 1
                witness.setdefault(
                    f'{r},{first}',
                    dict(p=p, v=v, oldest=oldend, tail=actual[len(word) :]),
                )
            return
        for d in (2, 3):
            m = 3**d
            t = ((1 - 2 * old) * pow(2 ** (jt + 1), -1, m)) % m
            nr = res + powers[kt] * t
            z = old + 2**jt * t
            need((2 * z - 1) % m == 0, 'tail cylinder divisibility')
            nh = 2**d * ((2 * z - 1) // m)
            walk(jt + d + 1, kt + d, nr, nh, first or d, d)

    walk(0, 0, 0, 0, 0, 0)
    obj = json.loads((HERE / f'completion_{b}.json').read_text())
    expected = {
        (r, d): w for p, r, d, w, *_ in obj['profiles'][ell]['phase_rows'] if p == code
    }
    need(
        dict(weights) == expected,
        'independent transported-tail count equals complete original count',
    )
    return dict(
        b=b,
        ell=ell,
        prefix=word,
        J=j,
        K=k,
        C=c,
        tail_odd_target=rem,
        interval_inclusive=[lo, hi],
        dyadic_modulus=dyadic,
        dyadic_phases=phases,
        weights=[[weights[r, d] for d in (2, 3)] for r in (4, 8, 12)],
        nodes=nodes,
        literal_integers=len(values),
        terminal_twins_removed=twins,
        witnesses=witness,
    )


results = []
for b, ell, word in ((60, 8, [2, 3, 3]), (60, 8, [3, 2, 2, 3]), (91, 8, [2, 2, 3, 3])):
    result = check(b, ell, word)
    results.append(result)
    print(
        json.dumps(
            {
                k: result[k]
                for k in (
                    'b',
                    'prefix',
                    'weights',
                    'nodes',
                    'literal_integers',
                    'interval_inclusive',
                    'dyadic_modulus',
                )
            }
        ),
        flush=True,
    )
(HERE / 'tail_weight_result.json').write_text(json.dumps(results, indent=2) + '\n')
