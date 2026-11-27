"""Retained-fit diagnostics and actual integer orbit controls; no divergence test."""

from pathlib import Path
from fractions import Fraction
import json, random, math
from runtime import OUTPUT

OLD_ASSETS = (
    Path(__file__).resolve().parents[3]
    / 'L5983_finite_state_fair_word_transfer/evidence/assets'
)
models = []
for k, r in enumerate(json.loads((OLD_ASSETS / 'support_examples.json').read_text())):
    scale = math.lcm(
        *[Fraction(x).denominator for mat in r['weights'] for row in mat for x in row],
        *[Fraction(x).denominator for x in r['initial']],
    )
    W = [
        [[int(Fraction(x) * scale) for x in row] for row in mat] for mat in r['weights']
    ]
    S = r['supports']
    types = r['types']
    ini = [int(Fraction(x) * scale) for x in r['initial']]

    def run(word, ini0=None, floor=True):
        x = ini if ini0 is None else ini0
        for b in word:
            x = [
                (min if types[b][i] == 'min' else max)(
                    x[j] + W[b][i][j] for j in S[b][i]
                )
                for i in range(3)
            ]
            if floor:
                x = [max(0, a) for a in x]
        return x

    def val(n):
        return scale * (n.bit_length() - 1) + run(map(int, bin(n)[3:]))[0]

    todo = [frozenset({0})]
    seen = set(todo)
    trans = {}
    for T in todo:
        out = []
        for b in (0, 1):
            U = frozenset(j for i in T for j in S[b][i])
            out.append(sorted(U))
            if U not in seen:
                seen.add(U)
                todo.append(U)
        trans[str(sorted(T))] = out
    probes = []
    for N in (1024, 4096, 16384):
        rng = random.Random(91 + N)
        w = [rng.randrange(2) for _ in range(N)]
        h = run(w, [0, 0, 0], False)
        g = run(w, [0, 0, 0], True)
        probes.append(
            {
                'N': N,
                'H_over_N': [str(Fraction(x, scale * N)) for x in h],
                'G_over_N': [str(Fraction(x, scale * N)) for x in g],
            }
        )
    endpoints = []
    for t, K in [(3, 32), (4, 256), (6, 1024)]:
        q = 3**t
        M = (3 ** (K + t)).bit_length() - 1
        a0 = pow(pow(2, K + 1, q), -1, q)
        if a0 % 2:
            a0 += q
        a = a0 + 2 * q * ((2**M - a0 + 2 * q - 1) // (2 * q))
        c = (a * 2 ** (K + 1) - 1) // q
        x = 2**t * c - 1
        y = a * 3**K - 1
        z = x
        for j in range(t + K + 1):
            z = z // 2 if z % 2 == 0 else (3 * z + 1) // 2
        if z != y:
            raise RuntimeError('bad integer segment')
        endpoints.append(
            {
                't': t,
                'K': K,
                'x': str(x),
                'y': str(y),
                'slack': str(Fraction(val(x) - val(y), scale)),
                'lengths': [x.bit_length() - 1, y.bit_length() - 1],
            }
        )
    models.append(
        {
            'model': k,
            'odd_min_support': S[1][0],
            'is_genuine_min': len(S[1][0]) >= 2,
            'backward_dependency_automaton': trans,
            'random_probes': probes,
            'integral_endpoints': endpoints,
            'control_slacks': [
                [x, y, str(Fraction(val(x) - val(y), scale))]
                for x, y in [(3, 5), (27, 445), (41, 167)]
            ],
        }
    )
controls = []
for multiplier, offset in [(3, -1), (5, 1)]:
    for t, K in [(1, 3), (3, 8), (4, 17)]:
        q = multiplier**t
        for a in range(2, 6 * q + 1, 2):
            if multiplier == 3:
                if (a * 2 ** (K + 1) + 1) % q:
                    continue
                c = (a * 2 ** (K + 1) + 1) // q
                x = 2**t * c + 1
                y = a * 3**K + 1
            else:
                if (a * 2 ** (K + 1) - 1) % q or (a - 2**K) % 3:
                    continue
                c = (a * 2 ** (K + 1) - 1) // q
                x = (2**t * c - 1) // 3
                y = (a * 5**K - 1) // 3
                if 3 * x + 1 != 2**t * c or 3 * y + 1 != a * 5**K:
                    raise RuntimeError('integrality')
            break
        else:
            raise RuntimeError('no CRT seed')
        z = x
        pattern = []
        for j in range(t + K + 1):
            pattern.append(z % 2)
            z = z // 2 if z % 2 == 0 else (multiplier * z + offset) // 2
        if z != y or pattern != [1] * t + [0] + [1] * K:
            raise RuntimeError('control path')
        controls.append(
            {
                'multiplier': multiplier,
                'offset': offset,
                't': t,
                'K': K,
                'a': a,
                'x': x,
                'y': y,
                'parity': pattern,
            }
        )
out = {
    'retained_models': models,
    'control_segments': controls,
    'scope': 'exact finite orbit identities and fit failures; samples assert no asymptotic law or divergence',
}
(OUTPUT / 'integer_controls.json').write_text(json.dumps(out, indent=2) + '\n')
print(
    json.dumps(
        {
            'models': len(models),
            'genuine_min_models': sum(m['is_genuine_min'] for m in models),
            'endpoint_slacks': [
                [p['slack'] for p in m['integral_endpoints']] for m in models
            ],
            'control_segments': len(controls),
        },
        indent=2,
    )
)
